# -*- coding: utf-8 -*-
"""生成 round-013 候选 2 补充材料 v1（S1 至 S4、S5 STROBE 副本、补充图 S1 归档）并逐项断言。"""
import csv
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
S2 = BASE / "论文流水线" / "阶段2-Eurostat接触方式材料因子"
SRC = BASE / "论文流水线" / "_src" / "round013_material_agent" / "stage3"
SUPP = S3 / "补充材料"
SUPP.mkdir(parents=True, exist_ok=True)

DATA = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
MD_PATH = S3 / "Manuscript_zh_v3_安全与环境学报.md"
STROBE = S3 / "STROBE_checklist_zh_v3.md"
FIG = S3 / "figures"

checks = []
fails = []


def check(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)[:300]})
    if not cond:
        fails.append(f"{name}: {detail}")


CN = {
    "AT": "奥地利", "BE": "比利时", "BG": "保加利亚", "CH": "瑞士", "CY": "塞浦路斯",
    "CZ": "捷克", "DE": "德国", "DK": "丹麦", "EE": "爱沙尼亚", "EL": "希腊",
    "ES": "西班牙", "FI": "芬兰", "FR": "法国", "HR": "克罗地亚", "HU": "匈牙利",
    "IE": "爱尔兰", "IS": "冰岛", "IT": "意大利", "LT": "立陶宛", "LU": "卢森堡",
    "LV": "拉脱维亚", "MT": "马耳他", "NL": "荷兰", "NO": "挪威", "PL": "波兰",
    "PT": "葡萄牙", "RO": "罗马尼亚", "SE": "瑞典", "SI": "斯洛文尼亚", "SK": "斯洛伐克",
    "UK": "英国",
}
GEOS = list(CN.keys())
MATS = [
    "MAT_0100", "MAT_0200", "MAT_0300", "MAT_0400", "MAT_0500", "MAT_0600", "MAT_0700",
    "MAT_0800", "MAT_0900", "MAT_1000", "MAT_1100", "MAT_1200", "MAT_1300", "MAT_1400",
    "MAT_1500", "MAT_1600", "MAT_1700", "MAT_1800", "MAT_1900", "MAT_2000", "MAT_9900",
]
LABEL = {
    "MAT_0100": "地面层构筑物与表面",
    "MAT_0200": "地上层构筑物与表面",
    "MAT_0300": "地下层构筑物与表面",
    "MAT_0400": "物料供应与分配系统",
    "MAT_0500": "电机与能量传输存储系统",
    "MAT_0600": "非动力手工具",
    "MAT_0700": "手持机械工具",
    "MAT_0800": "未指明动力源手工具",
    "MAT_0900": "便携或移动机器设备",
    "MAT_1000": "固定机器设备",
    "MAT_1100": "输送运输与存储系统",
    "MAT_1200": "陆地车辆",
    "MAT_1300": "其他运输工具",
    "MAT_1400": "物料、机器部件、碎片与粉尘",
    "MAT_1500": "化学、爆炸与生物物质",
    "MAT_1600": "安全装置与防护装备",
    "MAT_1700": "办公、个人与运动装备",
    "MAT_1800": "生物体与人",
    "MAT_1900": "大宗废弃物",
    "MAT_2000": "物理现象与自然要素",
    "MAT_9900": "其他材料因子",
}
YEARS = [str(y) for y in range(2014, 2025)]

# 读面板
with (S2 / "matagent_panel.csv").open(encoding="utf-8-sig") as fh:
    rows = list(csv.DictReader(fh))
for r in rows:
    r["year"] = r["year"]
    for k in ["total", "sum21", "completeness", "valid", "zero_report", "n_flag_cells",
              "n_missing_mat"] + MATS:
        if r.get(k, "") != "":
            r[k] = float(r[k])
        else:
            r[k] = None
panel = {(r["year"], r["geo"], r["severity"]): r for r in rows}
check("panel_rows_682", len(rows) == 682, len(rows))
check("panel_keys_31", sorted({r["geo"] for r in rows}) == sorted(GEOS), len({r["geo"] for r in rows}))

# 基础口径断言：2014 与 2024 无旗标、无缺失 MAT 的 valid 国
for yr in ("2014", "2024"):
    for geo in GEOS:
        for sev in ("D_GE4", "FAT"):
            r = panel[(yr, geo, sev)]
            if r["total"] is not None:
                check(f"flag0_{yr}_{geo}_{sev}", r["n_flag_cells"] == 0, r["n_flag_cells"])


def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def f2(x):
    return f"{x:.2f}"


def fp(p):
    if p is None:
        return "—"
    if p < 0.0001:
        return "<0.0001"
    return f"{p:.4f}"


def c_pct(frac):
    return f"{frac * 100:.2f}"


# ---------------- S1 ----------------
lines = []
lines.append("# 补充表S1 各国完整度与阈值国家名单（2014年与2024年）")
lines.append("")
lines.append("**Supplementary Table S1** Country-level completeness and threshold country lists, 2014 and 2024")
lines.append("")
lines.append("> 数据源：阶段2 `matagent_panel.csv`（682 行）与 `results_stage2.json` 的 `sample_flow` 与 `paired_fat_minus_ge4` 与 `change_2014_2024`。完整度＝21 类材料因子合计 sum21 除以官方 TOTAL。状态取值：主样本、valid 完整度不足0.90、完整度达标但FAT总数不足20、零值上报、原表缺失。零值上报指 TOTAL 大于 0 而 21 类全为 0，不视为零份额。2014 与 2024 年 31 国两严重度均无状态旗标。")
lines.append("")
lines.append("## S1A 各国完整度（2014年与2024年，31国×2年×2严重度）")
lines.append("")
lines.append("| 年份 | 国家代码 | 国家 | 严重度 | TOTAL | sum21 | 完整度/% | valid | 零值上报 | 主样本 | 状态说明 |")
lines.append("|---|---|---|---|---|---|---|---|---|---|---|")
main_dg = {yr: set(DATA["sample_flow"][yr]["D_GE4"]["main_countries"]) for yr in ("2014", "2024")}
main_fat = {yr: set(DATA["sample_flow"][yr]["FAT"]["main_countries"]) for yr in ("2014", "2024")}
zero_dg = {yr: set(DATA["sample_flow"][yr]["D_GE4"]["zero_countries"]) for yr in ("2014", "2024")}
zero_fat = {yr: set(DATA["sample_flow"][yr]["FAT"]["zero_countries"]) for yr in ("2014", "2024")}
missing_dg = {yr: set(DATA["sample_flow"][yr]["D_GE4"]["missing_countries"]) for yr in ("2014", "2024")}
missing_fat = {yr: set(DATA["sample_flow"][yr]["FAT"]["missing_countries"]) for yr in ("2014", "2024")}
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        sf = DATA["sample_flow"][yr][sev]
        check(f"s1_main_n_{yr}_{sev}", sf["n_main"] == len(sf["main_countries"]))
        check(f"s1_zero_n_{yr}_{sev}", sf["n_zero_zero_report"] == len(sf["zero_countries"]))
        check(f"s1_valid_n_{yr}_{sev}", sf["n_valid"] == sf["grid"] - len(sf["zero_countries"]) - len(sf["missing_countries"]))

for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        for geo in GEOS:
            r = panel[(yr, geo, sev)]
            main_set = main_dg[yr] if sev == "D_GE4" else main_fat[yr]
            zero_set = zero_dg[yr] if sev == "D_GE4" else zero_fat[yr]
            miss_set = missing_dg[yr] if sev == "D_GE4" else missing_fat[yr]
            if geo in miss_set:
                total = sum21 = comp = "—"
                flag_valid = "否"
                flag_zero = "—"
                in_main = "否"
                status = "原表缺失"
                check(f"s1_miss_panel_{yr}_{sev}_{geo}", r["total"] is None and r["valid"] == 0)
            elif geo in zero_set:
                total = f"{int(r['total']):,}"
                sum21 = "0"
                comp = "0.00"
                flag_valid = "否"
                flag_zero = "是"
                in_main = "否"
                status = "零值上报"
                check(f"s1_zero_panel_{yr}_{sev}_{geo}", r["total"] > 0 and r["sum21"] == 0 and r["zero_report"] == 1)
            else:
                total = f"{int(r['total']):,}"
                sum21 = f"{int(r['sum21']):,}"
                comp = c_pct(r["completeness"])
                flag_valid = "是"
                flag_zero = "否"
                in_main = "是" if geo in main_set else "否"
                if geo in main_set:
                    status = "主样本"
                elif sev == "FAT" and r["completeness"] >= 0.90:
                    status = "完整度达标但FAT总数不足20"
                else:
                    status = "valid 完整度不足0.90"
                check(f"s1_valid_panel_{yr}_{sev}_{geo}", r["valid"] == 1 and r["zero_report"] == 0)
                check(f"s1_comp_ge_{yr}_{sev}_{geo}", r["completeness"] >= 0.90 if geo in main_set else True)
            lines.append(f"| {yr} | {geo} | {CN[geo]} | {sev} | {total} | {sum21} | {comp} | {flag_valid} | {flag_zero} | {in_main} | {status} |")

check("s1_rows_124", sum(1 for x in lines if x.startswith("| 20")) == 124, sum(1 for x in lines if x.startswith("| 20")))

lines.append("")
lines.append("## S1B 完整度门槛国家名单（按年份与严重度）")
lines.append("")
lines.append("| 年份 | 严重度 | 门槛 | 国家数 | 国家名单 |")
lines.append("|---|---|---|---|---|")
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        sf = DATA["sample_flow"][yr][sev]
        for thr in ("0.8", "0.85", "0.9", "0.95"):
            cs = sf["threshold_countries"][thr]
            check(f"s1_thr_cnt_{yr}_{sev}_{thr}", sf["threshold_counts"][thr] == len(cs))
            lines.append(f"| {yr} | {sev} | {thr} | {len(cs)} | {'、'.join(cs)} |")
        mc = sf["main_countries"]
        lines.append(f"| {yr} | {sev} | 主样本（完整度不低于0.90且无旗标{'，FAT另TOTAL不低于20' if sev == 'FAT' else ''}） | {len(mc)} | {'、'.join(mc)} |")

lines.append("")
lines.append("## S1C 主样本、零值国、缺失国与配对样本国家名单")
lines.append("")
lines.append("| 组别 | 年份 | 国家数 | 国家名单 |")
lines.append("|---|---|---|---|")
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        sf = DATA["sample_flow"][yr][sev]
        lines.append(f"| 主样本 {sev} | {yr} | {len(sf['main_countries'])} | {'、'.join(sf['main_countries'])} |")
        lines.append(f"| 零值国 {sev} | {yr} | {len(sf['zero_countries'])} | {'、'.join(sf['zero_countries'])} |")
        lines.append(f"| 原表缺失 {sev} | {yr} | {len(sf['missing_countries'])} | {'、'.join(sf['missing_countries']) if sf['missing_countries'] else '无'} |")
for yr in ("2014", "2024"):
    q = DATA["paired_fat_minus_ge4"][yr]
    for k, nm in (("main", "同国同年FAT减D_GE4主配对"), ("all_valid", "同国同年FAT减D_GE4全部valid配对")):
        cs = q[k]["countries"]
        check(f"s1_pair_n_{yr}_{k}", q[k]["n_pairs"] == len(cs))
        lines.append(f"| {nm} | {yr} | {len(cs)} | {'、'.join(cs)} |")
for sev in ("D_GE4", "FAT"):
    ch = DATA["change_2014_2024"][sev]
    for k, nm in (("main", "跨年配对变化主样本"), ("all_valid", "跨年配对变化全部valid")):
        cs = ch[k]["countries"]
        check(f"s1_change_n_{sev}_{k}", ch[k]["n_pairs"] == len(cs))
        lines.append(f"| {nm} {sev} | 2014至2024 | {len(cs)} | {'、'.join(cs)} |")

s1_path = SUPP / "补充表S1_各国完整度与阈值国家名单_2014_2024.md"
s1_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

# ---------------- S2 ----------------
L = []
L.append("# 补充表S2 年度描述序列与旗标（2014年至2024年）")
L.append("")
L.append("**Supplementary Table S2** Annual descriptive series and status flags, 2014 to 2024")
L.append("")
L.append("> 数据源：阶段2 `results_stage2.json` 的 `annual_series` 与 `flags`。年度样本按完整度不低于 0.90 且无旗标筛选，FAT 另加 TOTAL 不低于 20 起。年度国家集合逐年变化且 2020 年出现大面积 b 旗标（时间序列断点），因此年度间数值只作描述，不作趋势解释。")
L.append("")
L.append("## S2A 年度样本数与主样本内旗标")
L.append("")
L.append("| 年份 | D_GE4 主样本国家数 | D_GE4 主样本内带旗标国家数 | D_GE4 带旗标国家 | FAT 主样本国家数 | FAT 主样本内带旗标国家数 | FAT 带旗标国家 | 全表旗标格数 | 全表旗标类型 | 全表带旗标geo数 |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
for yr in YEARS:
    a = DATA["annual_series"][yr]
    fl = DATA["flags"][yr]
    dgf = "、".join(a["D_GE4"]["flagged_countries"]) or "无"
    fatf = "、".join(a["FAT"]["flagged_countries"]) or "无"
    types = "、".join(f"{k}={v}" for k, v in fl["by_type"].items()) or "无"
    L.append(f"| {yr} | {a['D_GE4']['n']} | {a['D_GE4']['n_flagged']} | {dgf} | {a['FAT']['n']} | {a['FAT']['n_flagged']} | {fatf} | {fl['total']} | {types} | {fl['n_geos']} |")
    check(f"s2_nflag_le_n_{yr}", a["D_GE4"]["n_flagged"] <= a["D_GE4"]["n"] and a["FAT"]["n_flagged"] <= a["FAT"]["n"])

L.append("")
L.append("## S2B 年度全表旗标汇总")
L.append("")
L.append("| 年份 | 旗标格数 | 旗标类型 | 带旗标geo数 |")
L.append("|---|---|---|---|")
for yr in YEARS:
    fl = DATA["flags"][yr]
    types = "、".join(f"{k}={v}" for k, v in fl["by_type"].items()) or "无"
    L.append(f"| {yr} | {fl['total']} | {types} | {fl['n_geos']} |")
tot_flags = sum(DATA["flags"][yr]["total"] for yr in YEARS)
check("s2_flags_sum_1562", tot_flags == 1562, tot_flags)
L.append("")
L.append("合计：2014 至 2024 年全表旗标格数共 1,562 格，均为 b 型，分布于 2017、2019、2020、2022 与 2023 年。")

for sev in ("D_GE4", "FAT"):
    L.append("")
    L.append(f"## S2{'C' if sev == 'D_GE4' else 'D'} 年度主样本21类中位份额（{sev}，%）")
    L.append("")
    L.append("| 材料因子 | 中文名称 | " + " | ".join(YEARS) + " |")
    L.append("|---|---|" + "---|" * len(YEARS))
    for m in MATS:
        vals = []
        for yr in YEARS:
            v = DATA["annual_series"][yr][sev]["medians_pp"].get(m)
            check(f"s2_val_{sev}_{yr}_{m}", v is not None, v)
            vals.append(f2(v) if v is not None else "—")
        L.append(f"| {m} | {LABEL[m]} | " + " | ".join(vals) + " |")

s2_path = SUPP / "补充表S2_年度描述序列与旗标_2014_2024.md"
s2_path.write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------------- S3 ----------------
L = []
L.append("# 补充表S3 完整度门槛、FAT计数门槛、分母口径与EU27汇总敏感性")
L.append("")
L.append("**Supplementary Table S3** Sensitivity to completeness threshold, FAT count threshold, denominator and EU27 aggregate")
L.append("")
L.append("> 数据源：阶段2 `results_stage2.json` 的 `sensitivity`。完整度门槛与 FAT 计数门槛敏感性针对 2024 年。分母口径为 2024 年主样本。EU27_2020 为 Eurostat 官方汇总代码的报告国人口加权聚合，完整度仅 35% 至 56%，只作残缺参照。")
L.append("")
L.append("## S3A 2024年完整度门槛敏感性")
L.append("")
L.append("| 门槛 | D_GE4 国家数 | D_GE4 MAT_0100 | D_GE4 MAT_1400 | D_GE4 MAT_1100 | D_GE4 MAT_0200 | D_GE4 MAT_0600 | FAT 国家数 | FAT MAT_1200 | FAT MAT_0100 | FAT MAT_1400 | FAT MAT_0900 | FAT MAT_1800 |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
order_thr = ["all_valid", "0.8", "0.85", "0.9", "0.95"]
nm_thr = {"all_valid": "全部 valid（FAT另TOTAL不低于20）", "0.8": "0.80", "0.85": "0.85", "0.9": "0.90 主样本", "0.95": "0.95"}
for thr in order_thr:
    x = DATA["sensitivity"]["completeness_thresholds"][thr]
    dg, fa = x["D_GE4"], x["FAT"]
    kd = dg["key_medians_pp"]
    kf = fa["key_medians_pp"]
    L.append("| " + " | ".join([
        nm_thr[thr], str(dg["n"]),
        f2(kd["MAT_0100"]), f2(kd["MAT_1400"]), f2(kd["MAT_1100"]), f2(kd["MAT_0200"]), f2(kd["MAT_0600"]),
        str(fa["n"]), f2(kf["MAT_1200"]), f2(kf["MAT_0100"]), f2(kf["MAT_1400"]), f2(kf["MAT_0900"]), f2(kf["MAT_1800"]),
    ]) + " |")
    check(f"s3a_n_countries_{thr}_dg", len(dg["countries"]) == dg["n"])
    check(f"s3a_n_countries_{thr}_fat", len(fa["countries"]) == fa["n"])

L.append("")
L.append("2024年完整度门槛国家名单：")
L.append("")
L.append("| 门槛 | 严重度 | 国家数 | 国家名单 |")
L.append("|---|---|---|---|")
for thr in order_thr:
    for sev in ("D_GE4", "FAT"):
        x = DATA["sensitivity"]["completeness_thresholds"][thr][sev]
        L.append(f"| {nm_thr[thr]} | {sev} | {x['n']} | {'、'.join(x['countries'])} |")

L.append("")
L.append("## S3B 2024年FAT计数门槛敏感性")
L.append("")
L.append("| FAT 计数门槛 | FAT 国家数 | 配对数 | FAT MAT_1200 | FAT MAT_0100 | FAT MAT_1400 | FAT MAT_0900 | FAT MAT_1800 | 配对 MAT_1200 | 配对 MAT_1400 | 配对 MAT_0100 | 配对 MAT_0900 | 配对 MAT_0600 |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for thr in ("0", "10", "20", "30", "50"):
    x = DATA["sensitivity"]["fat_count_thresholds"][thr]
    fk = x["fat_key_medians_pp"]
    pk = x["paired_medians_pp"]
    L.append("| " + " | ".join([
        thr, str(x["n_fat"]), str(x["n_pairs"]),
        f2(fk["MAT_1200"]), f2(fk["MAT_0100"]), f2(fk["MAT_1400"]), f2(fk["MAT_0900"]), f2(fk["MAT_1800"]),
        f2(pk["MAT_1200"]), f2(pk["MAT_1400"]), f2(pk["MAT_0100"]), f2(pk["MAT_0900"]), f2(pk["MAT_0600"]),
    ]) + " |")
    check(f"s3b_fat_set_{thr}", len(x["fat_countries"]) == x["n_fat"])
    check(f"s3b_pair_set_{thr}", len(x["pairs"]) == x["n_pairs"])

L.append("")
L.append("FAT计数门槛下的国家与配对名单：")
L.append("")
L.append("| FAT 计数门槛 | FAT 国家名单 | 配对名单 |")
L.append("|---|---|---|")
for thr in ("0", "10", "20", "30", "50"):
    x = DATA["sensitivity"]["fat_count_thresholds"][thr]
    pairs = ["-".join(p) if isinstance(p, list) else str(p) for p in x["pairs"]]
    L.append(f"| {thr} | {'、'.join(x['fat_countries'])} | {'、'.join(pairs)} |")

L.append("")
L.append("## S3C 2024年分母口径敏感性（sum21 对官方 TOTAL）")
L.append("")
den = DATA["sensitivity"]["denominator"]
L.append(f"2024年主样本 D_GE4 n={den['D_GE4']['n']}，样本完整度中位 {c_pct(den['D_GE4']['completeness_of_sample_median'])}%。FAT n={den['FAT']['n']}，样本完整度中位 {c_pct(den['FAT']['completeness_of_sample_median'])}%。差值为 sum21 分母减 TOTAL 分母，单位百分点。")
max_diff = 0.0
L.append("")
L.append("| 材料因子 | 中文名称 | D_GE4 sum21分母/% | D_GE4 TOTAL分母/% | D_GE4 差/百分点 | FAT sum21分母/% | FAT TOTAL分母/% | FAT 差/百分点 |")
L.append("|---|---|---|---|---|---|---|---|")
for m in MATS:
    a = den["D_GE4"]["sum21_medians_pp"][m]
    b = den["D_GE4"]["total_medians_pp"][m]
    c = den["FAT"]["sum21_medians_pp"][m]
    d = den["FAT"]["total_medians_pp"][m]
    max_diff = max(max_diff, abs(a - b), abs(c - d))
    L.append(f"| {m} | {LABEL[m]} | {f2(a)} | {f2(b)} | {f2(a - b)} | {f2(c)} | {f2(d)} | {f2(c - d)} |")
check("s3c_max_diff_lt_0.6", max_diff < 0.6, round(max_diff, 4))

L.append("")
L.append("## S3D EU27_2020 官方聚合参照")
L.append("")
L.append("| 年份 | 严重度 | TOTAL | sum21 | 完整度/% | 旗标 |")
L.append("|---|---|---|---|---|---|")
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        e = DATA["sensitivity"]["eu27_reference"][yr][sev]
        fl = "、".join(f"{k}={v}" for k, v in e["flags"].items()) or "无"
        L.append(f"| {yr} | {sev} | {int(e['total']):,} | {int(e['sum21']):,} | {c_pct(e['completeness'])} | {fl} |")
L.append("")
L.append("| 材料因子 | 中文名称 | 2014 D_GE4/% | 2014 FAT/% | 2024 D_GE4/% | 2024 FAT/% |")
L.append("|---|---|---|---|---|---|")
for m in MATS:
    vals = [DATA["sensitivity"]["eu27_reference"][yr][sev]["shares_pp"][m] for yr in ("2014", "2024") for sev in ("D_GE4", "FAT")]
    L.append(f"| {m} | {LABEL[m]} | {f2(vals[0])} | {f2(vals[1])} | {f2(vals[2])} | {f2(vals[3])} |")

s3_path = SUPP / "补充表S3_完整度门槛_FAT计数门槛_分母口径与EU27汇总敏感性.md"
s3_path.write_text("\n".join(L) + "\n", encoding="utf-8")


# ---------------- S4 ----------------
def paired_block(L, block, title, desc, n_label="对数"):
    L.append("")
    L.append(f"## {title}")
    L.append("")
    L.append(desc)
    L.append("")
    L.append("| 材料因子 | 中文名称 | 中位差/pp | IQR/pp | 正/负/零 | bootstrap 95%区间/pp | Wilcoxon p | 符号检验 p | 置换均值 p | BH q |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    cats = block["categories"]
    check(f"s4_{title}_ncats", len(cats) == 21, len(cats))
    for m in MATS:
        c = cats[m]
        pos = f"{c['n_positive']}/{c['n_negative']}/{c['n_zero']}"
        L.append(f"| {m} | {LABEL[m]} | {f2(c['median_pp'])} | {f2(c['q1_pp'])} 至 {f2(c['q3_pp'])} | {pos} | {f2(c['boot_ci_low_pp'])} 至 {f2(c['boot_ci_high_pp'])} | {fp(c['wilcoxon_p'])} | {fp(c['sign_test_p'])} | {fp(c['perm_mean_p'])} | {fp(c['bh_q_wilcoxon'])} |")


def change_block(L, block, title, desc):
    L.append("")
    L.append(f"## {title}")
    L.append("")
    L.append(desc)
    L.append("")
    L.append("| 材料因子 | 中文名称 | 中位变化/pp | IQR/pp | 升/降/零 | bootstrap 95%区间/pp | Wilcoxon p | 符号检验 p | 置换均值 p | BH q |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    cats = block["categories"]
    check(f"s4_{title}_ncats", len(cats) == 21, len(cats))
    for m in MATS:
        c = cats[m]
        pos = f"{c['n_up']}/{c['n_down']}/{c['n_zero']}"
        L.append(f"| {m} | {LABEL[m]} | {f2(c['median_pp'])} | {f2(c['q1_pp'])} 至 {f2(c['q3_pp'])} | {pos} | {f2(c['boot_ci_low_pp'])} 至 {f2(c['boot_ci_high_pp'])} | {fp(c['wilcoxon_p'])} | {fp(c['sign_test_p'])} | {fp(c['perm_mean_p'])} | {fp(c['bh_q_wilcoxon'])} |")


L = []
L.append("# 补充表S4 全部valid配对、符号检验与置换检验")
L.append("")
L.append("**Supplementary Table S4** All-valid paired differences and changes with Wilcoxon, sign and permutation tests")
L.append("")
L.append("> 数据源：阶段2 `results_stage2.json` 的 `paired_fat_minus_ge4` 与 `change_2014_2024`。配对差＝同国同年 FAT 份额减 D_GE4 份额，正值为致死端份额更高。bootstrap 区间为 2,000 次国家重采样（种子 20261226），p 为双侧 Wilcoxon 检验，符号检验为精确二项检验，置换检验为 20,000 次均值置换，BH q 为 21 类内 Benjamini-Hochberg 校正（基于 Wilcoxon p）。")
L.append("")
for yr, tag in (("2024", "S4A"), ("2014", "S4B")):
    blk = DATA["paired_fat_minus_ge4"][yr]["all_valid"]
    ctry = blk["countries"]
    paired_block(
        L, blk, f"{tag} {yr}年全部valid同国同年配对（FAT减D_GE4，n={blk['n_pairs']}对）",
        f"{yr} 年全部 valid 配对共 {blk['n_pairs']} 对，国家名单：{'、'.join(ctry)}。全部 valid 指两严重度均为 valid 且完整度不低于 0.90 且无旗标，不设 FAT 计数门槛。",
    )
for sev, tag in (("D_GE4", "S4C"), ("FAT", "S4D")):
    blk = DATA["change_2014_2024"][sev]["all_valid"]
    ctry = blk["countries"]
    change_block(
        L, blk, f"{tag} 2014年至2024年{sev}全部valid同国配对变化（n={blk['n_pairs']}对）",
        f"{sev} 全部 valid 跨年配对共 {blk['n_pairs']} 对，国家名单：{'、'.join(ctry)}。变化＝同国 2024 年份额减 2014 年份额，单位为百分点，属次要探索性分析。",
    )

# S4E 主配对样本的符号检验与置换检验
L.append("")
L.append("## S4E 主配对样本的符号检验与置换检验（2024年n=8对，2014年n=11对）")
L.append("")
L.append("| 材料因子 | 中文名称 | 2024 中位差/pp | 2024 符号检验 p | 2024 置换均值 p | 2024 BH q | 2014 中位差/pp | 2014 符号检验 p | 2014 置换均值 p | 2014 BH q |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
for m in MATS:
    a = DATA["paired_fat_minus_ge4"]["2024"]["main"]["categories"][m]
    b = DATA["paired_fat_minus_ge4"]["2014"]["main"]["categories"][m]
    L.append(f"| {m} | {LABEL[m]} | {f2(a['median_pp'])} | {fp(a['sign_test_p'])} | {fp(a['perm_mean_p'])} | {fp(a['bh_q_wilcoxon'])} | {f2(b['median_pp'])} | {fp(b['sign_test_p'])} | {fp(b['perm_mean_p'])} | {fp(b['bh_q_wilcoxon'])} |")

# S4F 主样本跨年变化检验
L.append("")
L.append("## S4F 主样本2014年至2024年跨年变化检验（D_GE4 n=13对，FAT n=9对）")
L.append("")
L.append("| 材料因子 | 中文名称 | D_GE4 中位变化/pp | D_GE4 符号检验 p | D_GE4 置换均值 p | D_GE4 BH q | FAT 中位变化/pp | FAT 符号检验 p | FAT 置换均值 p | FAT BH q |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
for m in MATS:
    a = DATA["change_2014_2024"]["D_GE4"]["main"]["categories"][m]
    b = DATA["change_2014_2024"]["FAT"]["main"]["categories"][m]
    L.append(f"| {m} | {LABEL[m]} | {f2(a['median_pp'])} | {fp(a['sign_test_p'])} | {fp(a['perm_mean_p'])} | {fp(a['bh_q_wilcoxon'])} | {f2(b['median_pp'])} | {fp(b['sign_test_p'])} | {fp(b['perm_mean_p'])} | {fp(b['bh_q_wilcoxon'])} |")

s4_path = SUPP / "补充表S4_全部valid配对_符号检验与置换检验.md"
s4_path.write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------------- S5 STROBE 副本 ----------------
s5_path = SUPP / "补充表S5_STROBE报告清单.md"
shutil.copyfile(STROBE, s5_path)
check("s5_strobe_identical", sha256(STROBE) == sha256(s5_path))

# ---------------- 补充图 S1 归档 ----------------
for src_name, dst_name in (
    ("FigureS1_sensitivity.png", "补充图S1_完整度与FAT计数门槛敏感性.png"),
    ("FigureS1_sensitivity.tif", "补充图S1_完整度与FAT计数门槛敏感性.tif"),
    ("FigureS1_source.csv", "补充图S1_source.csv"),
):
    sp = FIG / src_name
    dp = SUPP / dst_name
    shutil.copyfile(sp, dp)
    check(f"supp_fig_copy_{dst_name}", sha256(sp) == sha256(dp))

fig_note = """# 补充图S1 图注

**补充图S1** 2024年完整度门槛与FAT计数门槛敏感性。Panel A 为完整度门槛0.80至0.95与全部valid下D_GE4（5个关键类别）与FAT（5个关键类别）的中位份额。Panel B 为FAT计数门槛0起至50起下配对中位差与配对数。

**Supplementary Figure S1** Sensitivity to completeness threshold and FAT count threshold in 2024. Panel A shows median shares of five key categories in D_GE4 and FAT under completeness thresholds 0.80 to 0.95 and all valid. Panel B shows paired median differences and the number of pairs under FAT count thresholds 0 to 50.

数据来源：`results_stage2.json` 的 `sensitivity.completeness_thresholds` 与 `sensitivity.fat_count_thresholds`。源数据文件：`补充图S1_source.csv`（与 `figures/FigureS1_source.csv` 逐字节一致）。PNG 与 TIF 均为 600 dpi，宽 14.39 cm，图内文字 7.5 pt 宋体。
"""
(SUPP / "补充图注.md").write_text(fig_note, encoding="utf-8")

# ---------------- 补充材料清单 ----------------
manifest = f"""# 补充材料清单 · round-013 候选 2 中文投稿稿 v3（拟投《安全与环境学报》）

> 生成日期：2026-12-26 ｜ 对应正文稿：`Manuscript_zh_v3_安全与环境学报.md` 的补充材料列表 ｜ 生成脚本：`_src/round013_material_agent/stage3/build_supplementary_zh_v1.py` ｜ 校验脚本：`verify_supplementary_zh_v1.py` ｜ 数据来源：阶段2 `results_stage2.json` 与 `matagent_panel.csv`

| 编号 | 文件 | 内容 | 数据来源 |
|---|---|---|---|
| 补充表S1 | `补充表S1_各国完整度与阈值国家名单_2014_2024.md` | 2014与2024年31国×2严重度完整度明细、完整度门槛国家名单、主样本与零值国与缺失国与配对样本名单 | `matagent_panel.csv`、`results_stage2.json` 的 `sample_flow`、`paired_fat_minus_ge4`、`change_2014_2024` |
| 补充表S2 | `补充表S2_年度描述序列与旗标_2014_2024.md` | 2014至2024年年度样本数与旗标、旗标汇总、两严重度21类年度中位份额 | `annual_series`、`flags` |
| 补充表S3 | `补充表S3_完整度门槛_FAT计数门槛_分母口径与EU27汇总敏感性.md` | 2024年完整度门槛与FAT计数门槛敏感性、sum21与TOTAL分母逐类对照、EU27_2020汇总参照 | `sensitivity` |
| 补充表S4 | `补充表S4_全部valid配对_符号检验与置换检验.md` | 2014与2024全部valid配对、跨年全部valid变化、主样本符号检验与置换检验的全部21类结果 | `paired_fat_minus_ge4`、`change_2014_2024` |
| 补充图S1 | `补充图S1_完整度与FAT计数门槛敏感性.png` 与 `.tif` | 2024年完整度门槛与FAT计数门槛敏感性两面板图，600 dpi | `figures/FigureS1_source.csv` |
| 补充材料S5 | `补充表S5_STROBE报告清单.md` | STROBE 报告清单中文版全文，与 `STROBE_checklist_zh_v3.md` 逐字节一致 | 阶段3 `STROBE_checklist_zh_v3.md` |
| 图注 | `补充图注.md` | 补充图S1的中英文对照图注 | `figures/figure_sources.json` |
| 源数据 | `补充图S1_source.csv` | 补充图S1源数据，与 `figures/FigureS1_source.csv` 逐字节一致 | `figures/FigureS1_source.csv` |

说明：

1. 补充表S1至S5为Markdown文件，源数据为CSV文件，供后续排版与投稿系统提交使用。
2. 补充图S1按《安全与环境学报》单栏投稿版心与 600 dpi 归档，未改动图件内容与源数据。
3. 生成与校验未改 `Manuscript_zh_v3_安全与环境学报.md`、`STROBE_checklist_zh_v3.md`、`figures/` 目录、阶段1与阶段2任何文件、公开仓库、在投稿件、投稿台账与投稿锁。
"""
(SUPP / "补充材料清单.md").write_text(manifest, encoding="utf-8")

# 文件哈希记录
hashes = {}
for p in sorted(SUPP.iterdir()):
    if p.is_file():
        hashes[p.name] = {"bytes": p.stat().st_size, "sha256": sha256(p)}
res = {
    "checks": checks,
    "fails": fails,
    "n_checks": len(checks),
    "n_fails": len(fails),
    "files": hashes,
}
(SRC / "build_supplementary_zh_v1_check.json").write_text(
    json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"
)
print(f"checks={len(checks)} fails={len(fails)}")
for f in fails:
    print("FAIL:", f)
for name, meta in hashes.items():
    print(f"{name}\t{meta['bytes']}\t{meta['sha256'][:16]}")
sys.exit(1 if fails else 0)
