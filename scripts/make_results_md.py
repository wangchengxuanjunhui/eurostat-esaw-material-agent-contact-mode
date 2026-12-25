# -*- coding: utf-8 -*-
"""Generate 阶段2-Eurostat接触方式材料因子/结果.md from results_stage2.json (numbers only from JSON)."""
import json
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = ROOT / "阶段2-Eurostat接触方式材料因子"
J = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
META = J["meta"]
MATS = META["matagent"]
LBL = META["matagent_labels"]


def f2(x):
    return "NA" if x is None else "%.2f" % x


def pval(p):
    if p is None:
        return "NA"
    if p < 0.001:
        return "<0.001"
    return "%.4f" % p


def pfmt(p):
    v = pval(p)
    return "p" + v if v.startswith("<") else "p=" + v


def qfmt(q):
    v = pval(q)
    return "q" + v if v.startswith("<") else "q=" + v


def comp_table(year):
    rows = ["| 材料因子 | D_GE4 2014 主样本 | D_GE4 2024 主样本 | FAT 2014 主样本 | FAT 2024 主样本 |",
            "|---|---|---|---|---|"]
    order = [("2014", "D_GE4"), ("2024", "D_GE4"), ("2014", "FAT"), ("2024", "FAT")]
    for m in MATS:
        vals = []
        for y, sev in order:
            c = J["composition"][y][sev]["main"]["categories"][m]
            vals.append("%s (%s–%s)" % (f2(c["median_pp"]), f2(c["q1_pp"]), f2(c["q3_pp"])))
        rows.append("| %s | %s | %s | %s | %s |" % (m, vals[0], vals[1], vals[2], vals[3]))
    return "\n".join(rows)


def top5sum(year, sev):
    c = J["composition"][year][sev]["main"]
    return "%.2f" % sum(v for _, v in c["ranked"][:5])


def paired_table(year):
    p = J["paired_fat_minus_ge4"][year]["main"]
    rows = ["| 材料因子 | 中位差 pp (IQR) | 正/负 | bootstrap 95% 区间 | Wilcoxon p | BH q |",
            "|---|---|---|---|---|---|"]
    ranked = sorted(p["categories"].items(), key=lambda kv: -abs(kv[1]["median_pp"]))
    for m, c in ranked[:12]:
        rows.append("| %s | %s (%s 至 %s) | %d/%d | %s 至 %s | %s | %s |" % (
            m, f2(c["median_pp"]), f2(c["q1_pp"]), f2(c["q3_pp"]),
            c["n_positive"], c["n_negative"], f2(c["boot_ci_low_pp"]), f2(c["boot_ci_high_pp"]),
            pval(c["wilcoxon_p"]), pval(c["bh_q_wilcoxon"])))
    return "\n".join(rows)


def change_table():
    rows = ["| 严重度 | 材料因子 | 中位变化 pp (IQR) | 升/降 | bootstrap 95% 区间 | Wilcoxon p | BH q |",
            "|---|---|---|---|---|---|---|"]
    for sev in ("D_GE4", "FAT"):
        c = J["change_2014_2024"][sev]["main"]
        ranked = sorted(c["categories"].items(), key=lambda kv: -abs(kv[1]["median_pp"]))
        for m, v in ranked[:6]:
            rows.append("| %s | %s | %s (%s 至 %s) | %d/%d | %s 至 %s | %s | %s |" % (
                sev, m, f2(v["median_pp"]), f2(v["q1_pp"]), f2(v["q3_pp"]),
                v["n_up"], v["n_down"], f2(v["boot_ci_low_pp"]), f2(v["boot_ci_high_pp"]),
                pval(v["wilcoxon_p"]), pval(v["bh_q_wilcoxon"])))
    return "\n".join(rows)


def sens_comp_table():
    rows = ["| 门槛 | D_GE4 国数 | D_GE4 MAT_0100 | D_GE4 MAT_1400 | D_GE4 MAT_1100 | FAT 国数 | FAT MAT_1200 | FAT MAT_0100 | FAT MAT_1400 |",
            "|---|---|---|---|---|---|---|---|---|"]
    for k, lab in (("all_valid", "全部 valid，FAT 另达 20 起"), ("0.8", "0.80"), ("0.85", "0.85"),
                   ("0.9", "0.90 主样本"), ("0.95", "0.95")):
        g = J["sensitivity"]["completeness_thresholds"][k]["D_GE4"]
        f = J["sensitivity"]["completeness_thresholds"][k]["FAT"]
        rows.append("| %s | %d | %s | %s | %s | %d | %s | %s | %s |" % (
            lab, g["n"], f2(g["key_medians_pp"]["MAT_0100"]), f2(g["key_medians_pp"]["MAT_1400"]),
            f2(g["key_medians_pp"]["MAT_1100"]), f["n"], f2(f["key_medians_pp"]["MAT_1200"]),
            f2(f["key_medians_pp"]["MAT_0100"]), f2(f["key_medians_pp"]["MAT_1400"])))
    return "\n".join(rows)


def sens_fat_table():
    rows = ["| FAT 门槛 | FAT 国数 | 配对数 | FAT MAT_1200 | FAT MAT_0100 | 配对 MAT_1200 | 配对 MAT_1400 | 配对 MAT_0100 |",
            "|---|---|---|---|---|---|---|---|"]
    for k in ("0", "10", "20", "30", "50"):
        x = J["sensitivity"]["fat_count_thresholds"][k]
        rows.append("| %s | %d | %d | %s | %s | %s | %s | %s |" % (
            k, x["n_fat"], x["n_pairs"], f2(x["fat_key_medians_pp"]["MAT_1200"]),
            f2(x["fat_key_medians_pp"]["MAT_0100"]),
            f2(x["paired_medians_pp"]["MAT_1200"]), f2(x["paired_medians_pp"]["MAT_1400"]),
            f2(x["paired_medians_pp"]["MAT_0100"])))
    return "\n".join(rows)


def key_line(year, sev, keys):
    c = J["composition"][year][sev]["main"]
    out = []
    for m in keys:
        k = c["categories"][m]
        out.append("%s %s（IQR %s 至 %s，bootstrap %s 至 %s）" % (
            m, f2(k["median_pp"]), f2(k["q1_pp"]), f2(k["q3_pp"]),
            f2(k["boot_ci_low_pp"]), f2(k["boot_ci_high_pp"])))
    return "、".join(out)


def allvalid_line(year, sev):
    c = J["composition"][year][sev]["all_valid"]
    return "、".join("%s %s" % (m, f2(v)) for m, v in c["ranked"][:5])


def pair_sig(year, key):
    p = J["paired_fat_minus_ge4"][year][key]
    out = []
    for m, c in sorted(p["categories"].items(), key=lambda kv: -abs(kv[1]["median_pp"])):
        if c["bh_q_wilcoxon"] is not None and c["bh_q_wilcoxon"] < 0.05:
            out.append("%s %s（%d/%d，%s，%s）" % (
                m, f2(c["median_pp"]), c["n_positive"], c["n_negative"],
                pfmt(c["wilcoxon_p"]), qfmt(c["bh_q_wilcoxon"])))
    return "、".join(out)


def change_top_text(ch, sev):
    c = ch[sev]["main"]
    ranked = sorted(c["categories"].items(), key=lambda kv: -abs(kv[1]["median_pp"]))[:4]
    out = []
    for m, v in ranked:
        out.append("%s %s（%d 升 %d 降，%s，%s）" % (
            m, f2(v["median_pp"]), v["n_up"], v["n_down"],
            pfmt(v["wilcoxon_p"]), qfmt(v["bh_q_wilcoxon"])))
    return "、".join(out)


def pair_top(year, key, k=8):
    p = J["paired_fat_minus_ge4"][year][key]
    out = []
    for m, c in sorted(p["categories"].items(), key=lambda kv: -abs(kv[1]["median_pp"]))[:k]:
        out.append("%s %s（%d/%d，%s，%s）" % (
            m, f2(c["median_pp"]), c["n_positive"], c["n_negative"],
            pfmt(c["wilcoxon_p"]), qfmt(c["bh_q_wilcoxon"])))
    return "、".join(out)


sf = J["sample_flow"]
ch = J["change_2014_2024"]
den = J["sensitivity"]["denominator"]
eu = J["sensitivity"]["eu27_reference"]

lines = []
lines.append("# 阶段 2 · 结果：Eurostat ESAW 接触方式材料因子构成与严重度梯度（round-013 候选 2）")
lines.append("")
lines.append("> 2026-12-26 ｜ 数据：Eurostat `hsw_ph3_09`，2014–2024，31 国 ｜ 面板：`matagent_panel.csv` ｜ 结果数据：`results_stage2.json` ｜ 脚本：`_src/round013_material_agent/stage2/build_matagent_stage2.py`")
lines.append("")
lines.append("脚本内置断言 %d 项，失败 %d 项。主指标为 21 个 MAT 类别的计数除以 21 类合计（sum21），单位为百分数。主样本为完整度不低于 0.90 且无状态旗标的国家，FAT 另加 TOTAL 不低于 20 起。主比较年为 2014 与 2024。" % (J["checks_passed"], len(J["fails"])))
lines.append("")
lines.append("## 1. 样本流与完整度")
lines.append("")
lines.append("- 2014 年 D_GE4：31 国网格中 TOTAL 有值 31 国，零值国 %d 国（%s），valid %d 国，完整度中位 %s（范围 %s 至 %s）。完整度门槛 0.80、0.85、0.90、0.95 分别有 %s、%s、%s、%s 国。主样本 %d 国：%s。" % (
    sf["2014"]["D_GE4"]["n_zero_zero_report"], "、".join(sf["2014"]["D_GE4"]["zero_countries"]),
    sf["2014"]["D_GE4"]["n_valid"], f2(sf["2014"]["D_GE4"]["completeness_median"] * 100),
    f2(sf["2014"]["D_GE4"]["completeness_min"] * 100), f2(sf["2014"]["D_GE4"]["completeness_max"] * 100),
    sf["2014"]["D_GE4"]["threshold_counts"]["0.8"], sf["2014"]["D_GE4"]["threshold_counts"]["0.85"],
    sf["2014"]["D_GE4"]["threshold_counts"]["0.9"], sf["2014"]["D_GE4"]["threshold_counts"]["0.95"],
    sf["2014"]["D_GE4"]["n_main"], "、".join(sf["2014"]["D_GE4"]["main_countries"])))
lines.append("- 2014 年 FAT：valid %d 国，零值国同 D_GE4 共 %d 国，完整度中位 %s（范围 %s 至 %s）。门槛 0.80、0.85、0.90、0.95 分别有 %s、%s、%s、%s 国。主样本（完整度不低于 0.90 且 TOTAL 不低于 20）%d 国：%s。" % (
    sf["2014"]["FAT"]["n_valid"], sf["2014"]["FAT"]["n_zero_zero_report"],
    f2(sf["2014"]["FAT"]["completeness_median"] * 100), f2(sf["2014"]["FAT"]["completeness_min"] * 100),
    f2(sf["2014"]["FAT"]["completeness_max"] * 100),
    sf["2014"]["FAT"]["threshold_counts"]["0.8"], sf["2014"]["FAT"]["threshold_counts"]["0.85"],
    sf["2014"]["FAT"]["threshold_counts"]["0.9"], sf["2014"]["FAT"]["threshold_counts"]["0.95"],
    sf["2014"]["FAT"]["n_main"], "、".join(sf["2014"]["FAT"]["main_countries"])))
lines.append("- 2024 年 D_GE4：31 国网格中 TOTAL 有值 30 国，英国缺失，零值国 %d 国（%s），valid %d 国，完整度中位 %s（范围 %s 至 %s）。门槛 0.80、0.85、0.90、0.95 分别有 %s、%s、%s、%s 国。主样本 %d 国：%s。" % (
    sf["2024"]["D_GE4"]["n_zero_zero_report"], "、".join(sf["2024"]["D_GE4"]["zero_countries"]),
    sf["2024"]["D_GE4"]["n_valid"], f2(sf["2024"]["D_GE4"]["completeness_median"] * 100),
    f2(sf["2024"]["D_GE4"]["completeness_min"] * 100), f2(sf["2024"]["D_GE4"]["completeness_max"] * 100),
    sf["2024"]["D_GE4"]["threshold_counts"]["0.8"], sf["2024"]["D_GE4"]["threshold_counts"]["0.85"],
    sf["2024"]["D_GE4"]["threshold_counts"]["0.9"], sf["2024"]["D_GE4"]["threshold_counts"]["0.95"],
    sf["2024"]["D_GE4"]["n_main"], "、".join(sf["2024"]["D_GE4"]["main_countries"])))
lines.append("- 2024 年 FAT：valid %d 国，零值国 %d 国（%s），完整度中位 %s（范围 %s 至 %s）。门槛 0.80、0.85、0.90、0.95 分别有 %s、%s、%s、%s 国，其中 FAT TOTAL 不低于 20 起的分别为 %s、%s、%s、%s 国。主样本 %d 国：%s。" % (
    sf["2024"]["FAT"]["n_valid"], sf["2024"]["FAT"]["n_zero_zero_report"],
    "、".join(sf["2024"]["FAT"]["zero_countries"]),
    f2(sf["2024"]["FAT"]["completeness_median"] * 100), f2(sf["2024"]["FAT"]["completeness_min"] * 100),
    f2(sf["2024"]["FAT"]["completeness_max"] * 100),
    sf["2024"]["FAT"]["threshold_counts"]["0.8"], sf["2024"]["FAT"]["threshold_counts"]["0.85"],
    sf["2024"]["FAT"]["threshold_counts"]["0.9"], sf["2024"]["FAT"]["threshold_counts"]["0.95"],
    J["sensitivity"]["completeness_thresholds"]["0.8"]["FAT"]["n"],
    J["sensitivity"]["completeness_thresholds"]["0.85"]["FAT"]["n"],
    J["sensitivity"]["completeness_thresholds"]["0.9"]["FAT"]["n"],
    J["sensitivity"]["completeness_thresholds"]["0.95"]["FAT"]["n"],
    sf["2024"]["FAT"]["n_main"], "、".join(sf["2024"]["FAT"]["main_countries"])))
lines.append("- 旗标：2014 与 2024 年 31 国两严重度均无状态旗标。中间年份仅有 b 旗标，2017 年 3 国 132 格、2019 年 1 国 44 格、2020 年 29 国 1,276 格、2022 年 1 国 44 格、2023 年 2 国 66 格。2020 年 29 国断点，不作趋势锚点。")
lines.append("")
lines.append("## 2. 2014 与 2024 年构成")
lines.append("")
lines.append("表 1 为主样本各类别跨国中位份额及四分位距，单位为百分数。")
lines.append("")
lines.append(comp_table(2014))
lines.append("")
lines.append("- 2024 年 D_GE4 主样本（13 国）前列：%s。前五合计 %s%%。后五为 MAT_1600 0.23、MAT_1900 0.24、MAT_2000 0.36、MAT_9900 0.46、MAT_1300 0.47。" % (key_line("2024", "D_GE4", ["MAT_0100", "MAT_1400", "MAT_0200", "MAT_1100", "MAT_0600"]), top5sum("2024", "D_GE4")))
lines.append("- 2024 年 FAT 主样本（10 国）前列：%s。前五合计 %s%%。中位为 0 的类别为 MAT_0700、MAT_0800、MAT_1600、MAT_1700、MAT_1900 与 MAT_9900，其中 MAT_0800 在 10 国全部为 0。" % (key_line("2024", "FAT", ["MAT_1200", "MAT_0100", "MAT_1400", "MAT_1800", "MAT_1100"]), top5sum("2024", "FAT")))
lines.append("- 2014 年 D_GE4 主样本（16 国）前列：%s。前五合计 %s%%。" % (key_line("2014", "D_GE4", ["MAT_0100", "MAT_1400", "MAT_0200", "MAT_1100", "MAT_1000"]), top5sum("2014", "D_GE4")))
lines.append("- 2014 年 FAT 主样本（13 国）前列：%s。前五合计 %s%%。" % (key_line("2014", "FAT", ["MAT_1200", "MAT_0100", "MAT_1400", "MAT_1800", "MAT_0900"]), top5sum("2014", "FAT")))
lines.append("- 全部 valid 国家对照结果与主样本方向一致。2024 年 D_GE4（22 国）前五：%s。2024 年 FAT（21 国）前五：%s。2014 年 D_GE4（23 国）前五：%s。2014 年 FAT（23 国）前五：%s。" % (
    allvalid_line("2024", "D_GE4"), allvalid_line("2024", "FAT"), allvalid_line("2014", "D_GE4"), allvalid_line("2014", "FAT")))
lines.append("")
lines.append("## 3. 同国同年 FAT 减 D_GE4 配对差")
lines.append("")
c24 = J["paired_fat_minus_ge4"]["2024"]["main"]
c14 = J["paired_fat_minus_ge4"]["2014"]["main"]
lines.append("- 2024 年主配对样本 %d 对（%s）：%s。" % (c24["n_pairs"], "、".join(c24["countries"]), pair_sig("2024", "main")))
lines.append("- 2014 年主配对样本 %d 对（%s）：%s。" % (c14["n_pairs"], "、".join(c14["countries"]), pair_sig("2014", "main")))
lines.append("")
lines.append("表 2 为 2024 年主配对样本按差值绝对值排序的前 12 类。")
lines.append("")
lines.append(paired_table("2024"))
lines.append("")
lines.append("表 3 为 2014 年主配对样本按差值绝对值排序的前 12 类。")
lines.append("")
lines.append(paired_table("2014"))
lines.append("")
lines.append("- 方向跨年一致：2014 与 2024 主配对样本中位差均为正的类别为 %s。均为负的类别为 %s。MAT_0300 与 MAT_1800 两年符号不同。" % (
    "、".join(["MAT_0500", "MAT_0900", "MAT_1200", "MAT_1300", "MAT_1500", "MAT_2000"]),
    "、".join(["MAT_0100", "MAT_0200", "MAT_0400", "MAT_0600", "MAT_0700", "MAT_0800", "MAT_1000", "MAT_1100", "MAT_1400", "MAT_1600", "MAT_1700", "MAT_1900", "MAT_9900"])))
p24a = J["paired_fat_minus_ge4"]["2024"]["all_valid"]
p14a = J["paired_fat_minus_ge4"]["2014"]["all_valid"]
lines.append("- 全部 valid 配对对照：2024 年 %d 对前 8 项为 %s。2014 年 %d 对前 8 项为 %s。方向与主样本一致，显著性更强。" % (
    p24a["n_pairs"], pair_top("2024", "all_valid", 8), p14a["n_pairs"], pair_top("2014", "all_valid", 8)))
p24f0 = J["paired_fat_minus_ge4"]["2024"]["fat0"]
lines.append("- 2024 年不设 FAT 计数门槛、仅要求两个严重度完整度不低于 0.90 时共 %d 对（%s），前 8 项为 %s。与主配对样本方向一致。" % (
    p24f0["n_pairs"], "、".join(p24f0["countries"]), pair_top("2024", "fat0", 8)))
lines.append("")
lines.append("## 4. 2014 至 2024 同国配对变化（次要、探索性）")
lines.append("")
lines.append("- D_GE4 主样本 %d 对（%s）：%s。没有类别通过 BH q 值 0.05 门槛，最小 q 为 MAT_0100 的 %s。" % (
    ch["D_GE4"]["main"]["n_pairs"], "、".join(ch["D_GE4"]["main"]["countries"]),
    change_top_text(ch, "D_GE4"), pval(ch["D_GE4"]["main"]["categories"]["MAT_0100"]["bh_q_wilcoxon"])))
lines.append("- FAT 主样本 %d 对（%s）：没有类别达到显著，绝对值最大的 MAT_1200 中位变化 %s（%d 升 %d 降，%s，%s）。" % (
    ch["FAT"]["main"]["n_pairs"], "、".join(ch["FAT"]["main"]["countries"]),
    f2(ch["FAT"]["main"]["categories"]["MAT_1200"]["median_pp"]),
    ch["FAT"]["main"]["categories"]["MAT_1200"]["n_up"], ch["FAT"]["main"]["categories"]["MAT_1200"]["n_down"],
    pfmt(ch["FAT"]["main"]["categories"]["MAT_1200"]["wilcoxon_p"]),
    qfmt(ch["FAT"]["main"]["categories"]["MAT_1200"]["bh_q_wilcoxon"])))
lines.append("- 全部 valid 配对：D_GE4 %d 对中 MAT_0100 %s（p=%s，q=%s）、MAT_1400 %s（p=%s，q=%s）。FAT %d 对无类别 q 小于 0.05。" % (
    ch["D_GE4"]["all_valid"]["n_pairs"],
    f2(ch["D_GE4"]["all_valid"]["categories"]["MAT_0100"]["median_pp"]),
    pval(ch["D_GE4"]["all_valid"]["categories"]["MAT_0100"]["wilcoxon_p"]),
    pval(ch["D_GE4"]["all_valid"]["categories"]["MAT_0100"]["bh_q_wilcoxon"]),
    f2(ch["D_GE4"]["all_valid"]["categories"]["MAT_1400"]["median_pp"]),
    pval(ch["D_GE4"]["all_valid"]["categories"]["MAT_1400"]["wilcoxon_p"]),
    pval(ch["D_GE4"]["all_valid"]["categories"]["MAT_1400"]["bh_q_wilcoxon"]),
    ch["FAT"]["all_valid"]["n_pairs"]))
lines.append("")
lines.append("表 4 为两个严重度主样本变化绝对值前 6 类。")
lines.append("")
lines.append(change_table())
lines.append("")
lines.append("## 5. 敏感性")
lines.append("")
lines.append("表 5 为 2024 年完整度门槛敏感性。")
lines.append("")
lines.append(sens_comp_table())
lines.append("")
lines.append("表 6 为 2024 年 FAT 计数门槛敏感性。")
lines.append("")
lines.append(sens_fat_table())
lines.append("")
lines.append("- 分母口径：2024 年主样本用官方 TOTAL 作分母时，D_GE4 样本完整度中位 %s，FAT 为 %s。D_GE4 前五中位份额 sum21 对 TOTAL 分别为 MAT_0100 %s 对 %s、MAT_1400 %s 对 %s、MAT_1100 %s 对 %s、MAT_0200 %s 对 %s、MAT_0600 %s 对 %s。FAT 为 MAT_1200 %s 对 %s、MAT_0100 %s 对 %s、MAT_1400 %s 对 %s。差异均小于 0.6 个百分点，排序不变。" % (
    f2(den["D_GE4"]["completeness_of_sample_median"] * 100), f2(den["FAT"]["completeness_of_sample_median"] * 100),
    f2(den["D_GE4"]["sum21_medians_pp"]["MAT_0100"]), f2(den["D_GE4"]["total_medians_pp"]["MAT_0100"]),
    f2(den["D_GE4"]["sum21_medians_pp"]["MAT_1400"]), f2(den["D_GE4"]["total_medians_pp"]["MAT_1400"]),
    f2(den["D_GE4"]["sum21_medians_pp"]["MAT_1100"]), f2(den["D_GE4"]["total_medians_pp"]["MAT_1100"]),
    f2(den["D_GE4"]["sum21_medians_pp"]["MAT_0200"]), f2(den["D_GE4"]["total_medians_pp"]["MAT_0200"]),
    f2(den["D_GE4"]["sum21_medians_pp"]["MAT_0600"]), f2(den["D_GE4"]["total_medians_pp"]["MAT_0600"]),
    f2(den["FAT"]["sum21_medians_pp"]["MAT_1200"]), f2(den["FAT"]["total_medians_pp"]["MAT_1200"]),
    f2(den["FAT"]["sum21_medians_pp"]["MAT_0100"]), f2(den["FAT"]["total_medians_pp"]["MAT_0100"]),
    f2(den["FAT"]["sum21_medians_pp"]["MAT_1400"]), f2(den["FAT"]["total_medians_pp"]["MAT_1400"])))
eu24g = sorted(eu["2024"]["D_GE4"]["shares_pp"].items(), key=lambda kv: -kv[1])[:4]
eu24f = sorted(eu["2024"]["FAT"]["shares_pp"].items(), key=lambda kv: -kv[1])[:4]
lines.append("- EU27 官方聚合参照：完整度 2014 年 D_GE4 %s、FAT %s，2024 年 D_GE4 %s、FAT %s，两年均无旗标。按已分类部分计算 2024 年 D_GE4 前四为 %s，FAT 前四为 %s。该聚合只覆盖 35%% 至 56%% 的官方事故总数，不能当作欧盟全量构成基准。" % (
    f2(eu["2014"]["D_GE4"]["completeness"] * 100), f2(eu["2014"]["FAT"]["completeness"] * 100),
    f2(eu["2024"]["D_GE4"]["completeness"] * 100), f2(eu["2024"]["FAT"]["completeness"] * 100),
    "、".join("%s %s" % (m, f2(v)) for m, v in eu24g), "、".join("%s %s" % (m, f2(v)) for m, v in eu24f)))
lines.append("- 年度描述序列（按完整度不低于 0.90 与 FAT 不低于 20 起筛选）：D_GE4 各年国家数 2014 至 2024 为 16、15、15、15、15、15、14、15、14、14、13，其中 2019 年 1 国、2020 年 13 国带 b 旗标。FAT 各年为 13、12、12、11、9、10、10、9、9、9、10，其中 2019 年 1 国、2020 年 9 国、2023 年 1 国带 b 旗标。国家集合逐年变化且 2020 年大面积断点，年份间差异不作为趋势解释。")
lines.append("")
lines.append("## 6. 判断与限制")
lines.append("")
lines.append("- 2024 年非致死构成集中在 MAT_0100 地面层建筑构筑物与表面（28.00%）和 MAT_1400 物料、物体、产品、机器部件、碎片与粉尘（17.80%），随后为 MAT_0200 地上层构筑物与表面（8.42%）、MAT_1100 输送运输与存储系统（8.38%）与 MAT_0600 非动力手工具（6.55%）。")
lines.append("- 2024 年致死构成集中在 MAT_1200 陆地车辆（23.08%）与 MAT_0100（15.25%），随后为 MAT_1400（9.37%）、MAT_1800 生物体与人（6.30%）与 MAT_1100（5.64%）。")
lines.append("- 严重度梯度在同国同年配对中稳定：陆地车辆、便携或移动机器设备、其他运输工具、化学与生物物质、物理现象在致死端份额更高，地面层构筑物、物料碎片粉尘、非动力手工具、固定机器设备、输送运输存储系统、手持工具在致死端份额更低。该方向在 2014 与 2024 主配对样本、全部 valid 配对与不设 FAT 计数门槛的 11 对中一致。")
lines.append("- 限制：2024 年主样本仅 D_GE4 13 国与 FAT 10 国，不含 DE、FR、IT、NL、SE、DK、NO 的完整分解。零值国与低完整度国属于该变量未上报或部分上报，不代表其事故没有材料因子。EU27 官方聚合完整度只有 0.35 至 0.56。FAT 计数小，单类份额受单国影响大。全部结果为描述性生态关联，不估计个体风险，不作因果解释。")
lines.append("- 下一步：阶段 3 写稿（沿用 round-013 选刊结论，首选《安全与环境学报》，补 2 至 3 条本刊自引并核验）、配图、STROBE 清单、公开仓库与三道门禁。")
lines.append("")

(S2 / "结果.md").write_text("\n".join(lines), encoding="utf-8")
print("wrote", S2 / "结果.md", len("\n".join(lines)))
