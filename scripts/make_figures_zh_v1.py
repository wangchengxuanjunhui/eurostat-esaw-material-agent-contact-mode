# -*- coding: utf-8 -*-
"""round-013 候选 2（Eurostat ESAW 接触方式材料因子 hsw_ph3_09）
按《安全与环境学报》投稿须知与 2026-12-25 质量标准（600 dpi）生成中文投稿稿图件：
  图1 2014 与 2024 年各国分解完整度（D_GE4 与 FAT），0.90 门槛线，零值国以 0 标示
  图2 2024 年主样本 21 类材料因子中位份额，Panel A D_GE4（n=13），Panel B FAT（n=10）
  图3 同国同年致死减非致死配对差，2024 年主配对 n=8 与 2014 年主配对 n=11，
      点和区间为中位差与 bootstrap 95% 区间
  补充图S1 完整度门槛与 FAT 计数门槛敏感性（2024 年）

数据全部直接读自阶段 2 的 results_stage2.json 与 matagent_panel.csv，不重算。
输出目录：论文流水线/阶段3-Eurostat接触方式材料因子/figures/
  Figure1_completeness.png/.tif, Figure1_source.csv
  Figure2_2024_composition.png/.tif, Figure2_source.csv
  Figure3_paired_difference.png/.tif, Figure3_source.csv
  FigureS1_sensitivity.png/.tif, FigureS1_source.csv
  figure_sources.json
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-Eurostat接触方式材料因子"
S3 = BASE / "阶段3-Eurostat接触方式材料因子"
OUT = S3 / "figures"
OUT.mkdir(exist_ok=True)

with open(S2 / "results_stage2.json", encoding="utf-8") as fh:
    R = json.load(fh)

# ------------------------------------------------------------------ panel CSV
PANEL = {}
with open(S2 / "matagent_panel.csv", encoding="utf-8-sig") as fh:
    for row in csv.DictReader(fh):
        PANEL[(int(row["year"]), row["geo"], row["severity"])] = row

MATS = [f"MAT_{i:02d}00" for i in [1, 2, 3, 4, 5, 6, 7, 8, 9]] + \
       [f"MAT_{i}00" for i in range(10, 20)] + ["MAT_2000", "MAT_9900"]
assert len(MATS) == 21
MATS_SET = set(MATS)

# 中文类别名（与 Manuscript_zh_v1_安全与环境学报.md 表2 完全一致）
LABEL_CN = {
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

BLUE = "#2166ac"
ORANGE = "#d95f02"
GREY = "#666666"
W_IN = 16.0 / 2.54

plt.rcParams.update({
    "font.family": "SimSun",
    "axes.unicode_minus": False,
    "font.size": 7.5,
    "axes.titlesize": 8,
    "axes.labelsize": 7.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 6.6,
    "figure.dpi": 150,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "mathtext.default": "regular",
})


def save(fig, stem):
    fig.savefig(OUT / (stem + ".png"), dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02)
    fig.savefig(OUT / (stem + ".tif"), dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02)
    plt.close(fig)


def fnum(x, nd=2):
    return None if x is None else round(float(x), nd)


# ================================================================== 数据校验
def build_figure1_rows():
    rows = []
    for year in (2014, 2024):
        for geo in sorted({g for (y, g, _) in PANEL if y == year}):
            for sev in ("D_GE4", "FAT"):
                r = PANEL[(year, geo, sev)]
                tot_s = r["total"].strip()
                total = float(tot_s) if tot_s else None
                sum21 = float(r["sum21"]) if r["sum21"].strip() else 0.0
                comp = float(r["completeness"]) if r["completeness"].strip() else None
                valid = int(r["valid"])
                zero = int(r["zero_report"])
                if total is None:
                    in_main = 0
                    state = "missing"
                elif zero == 1:
                    in_main = 0
                    state = "zero_report"
                else:
                    in_main = int(valid == 1 and comp is not None and comp >= 0.90 and
                                  (sev == "D_GE4" or total >= 20.0))
                    state = "valid"
                rows.append({
                    "year": year, "geo": geo, "severity": sev,
                    "total": None if total is None else int(round(total)),
                    "sum21": int(round(sum21)),
                    "completeness_pct": None if comp is None else round(comp * 100.0, 4),
                    "valid": valid, "zero_report": zero, "state": state,
                    "in_main_sample": in_main,
                })
    return rows


def check_all():
    # 1) 样本流与 JSON 一致
    expect = {
        (2014, "D_GE4"): dict(total=31, zero=8, valid=23, main=16),
        (2014, "FAT"): dict(total=31, zero=8, valid=23, main=13),
        (2024, "D_GE4"): dict(total=30, zero=8, valid=22, main=13),
        (2024, "FAT"): dict(total=30, zero=9, valid=21, main=10),
    }
    for (yr, sev), e in expect.items():
        flow = R["sample_flow"][str(yr)][sev]
        assert flow["n_total_present"] == e["total"], (yr, sev, flow["n_total_present"])
        assert flow["n_zero_zero_report"] == e["zero"], (yr, sev, flow["n_zero_zero_report"])
        assert flow["n_valid"] == e["valid"], (yr, sev, flow["n_valid"])
        assert flow["n_main"] == e["main"], (yr, sev, flow["n_main"])
    # 2) 完整度中位数与表1一致
    med = {
        (2014, "D_GE4"): 93.20, (2014, "FAT"): 92.68,
        (2024, "D_GE4"): 93.53, (2024, "FAT"): 94.55,
    }
    for (yr, sev), v in med.items():
        got = round(R["sample_flow"][str(yr)][sev]["completeness_median"] * 100, 2)
        assert abs(got - v) < 1e-9, (yr, sev, got, v)
    # 3) 2024 年构成主表关键值
    comp = R["composition"]["2024"]
    assert comp["D_GE4"]["main"]["n"] == 13 and comp["FAT"]["main"]["n"] == 10
    assert round(comp["D_GE4"]["main"]["categories"]["MAT_0100"]["median_pp"], 2) == 28.00
    assert round(comp["D_GE4"]["main"]["categories"]["MAT_1400"]["median_pp"], 2) == 17.80
    assert round(comp["FAT"]["main"]["categories"]["MAT_1200"]["median_pp"], 2) == 23.08
    # 4) 配对主样本 n 与关键小区间
    assert R["paired_fat_minus_ge4"]["2024"]["main"]["n_pairs"] == 8
    assert R["paired_fat_minus_ge4"]["2014"]["main"]["n_pairs"] == 11
    p24 = R["paired_fat_minus_ge4"]["2024"]["main"]["categories"]["MAT_1200"]
    assert round(p24["median_pp"], 2) == 15.98
    assert round(p24["boot_ci_low_pp"], 2) == 12.06
    assert round(p24["boot_ci_high_pp"], 2) == 23.78
    assert round(p24["bh_q_wilcoxon"], 4) == 0.0363
    # 5) 面板构建后的主样本名单与 JSON 一致
    rows = build_figure1_rows()
    for yr in (2014, 2024):
        for sev in ("D_GE4", "FAT"):
            got = sorted(r["geo"] for r in rows if r["year"] == yr and r["severity"] == sev and r["in_main_sample"] == 1)
            assert got == sorted(R["sample_flow"][str(yr)][sev]["main_countries"]), (yr, sev)
            zeros = sorted(r["geo"] for r in rows if r["year"] == yr and r["severity"] == sev and r["state"] == "zero_report")
            assert zeros == sorted(R["sample_flow"][str(yr)][sev]["zero_countries"]), (yr, sev, zeros)
    return rows


# ================================================================== 源数据 CSV
def write_source_csvs(fig1_rows):
    # Figure1_source.csv
    with open(OUT / "Figure1_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["year", "geo", "severity", "total", "sum21",
                                           "completeness_pct", "valid", "zero_report",
                                           "state", "in_main_sample"])
        w.writeheader()
        for r in fig1_rows:
            w.writerow(r)

    # Figure2_source.csv（2024 年两个严重度各 21 类，长表）
    with open(OUT / "Figure2_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["year", "severity", "n", "matagent", "label_cn", "median_pct",
                    "q1_pct", "q3_pct", "median_rank"])
        for sev in ("D_GE4", "FAT"):
            block = R["composition"]["2024"][sev]["main"]
            assert block["n"] == (13 if sev == "D_GE4" else 10)
            cats = block["categories"]
            assert set(cats) == MATS_SET
            ranked = [m for m, _ in sorted(cats.items(), key=lambda kv: (-kv[1]["median_pp"], kv[0]))]
            rank = {m: i + 1 for i, m in enumerate(ranked)}
            for m in MATS:
                v = cats[m]
                w.writerow([2024, sev, block["n"], m, LABEL_CN[m],
                            fnum(v["median_pp"]), fnum(v["q1_pp"]), fnum(v["q3_pp"]), rank[m]])

    # Figure3_source.csv（2024 与 2014 年配对差，长表）
    with open(OUT / "Figure3_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["year", "n_pairs", "matagent", "label_cn", "median_pp", "q1_pp", "q3_pp",
                    "boot_ci_low_pp", "boot_ci_high_pp", "n_positive", "n_negative",
                    "wilcoxon_p", "bh_q_wilcoxon", "sign_test_p", "perm_mean_p",
                    "ci_excludes_zero", "q_lt_05"])
        for yr in ("2024", "2014"):
            block = R["paired_fat_minus_ge4"][yr]["main"]
            cats = block["categories"]
            assert set(cats) == MATS_SET
            for m in MATS:
                v = cats[m]
                ci_ex = int(v["boot_ci_low_pp"] > 0 or v["boot_ci_high_pp"] < 0)
                qlt = int(v["bh_q_wilcoxon"] < 0.05)
                w.writerow([int(yr), block["n_pairs"], m, LABEL_CN[m],
                            fnum(v["median_pp"]), fnum(v["q1_pp"]), fnum(v["q3_pp"]),
                            fnum(v["boot_ci_low_pp"]), fnum(v["boot_ci_high_pp"]),
                            v["n_positive"], v["n_negative"],
                            round(v["wilcoxon_p"], 6), round(v["bh_q_wilcoxon"], 6),
                            round(v["sign_test_p"], 6), round(v["perm_mean_p"], 6),
                            ci_ex, qlt])

    # FigureS1_source.csv（2024 年敏感性：完整度门槛 + FAT 计数门槛）
    with open(OUT / "FigureS1_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["panel", "year", "threshold", "severity", "n_countries",
                    "matagent", "label_cn", "median_pct", "n_fat", "n_pairs",
                    "paired_median_pp"])
        sc = R["sensitivity"]["completeness_thresholds"]
        key_cats = {"D_GE4": ["MAT_0100", "MAT_1400", "MAT_1100", "MAT_0200"],
                    "FAT": ["MAT_1200", "MAT_0100", "MAT_1400", "MAT_0900"]}
        for thr in ["0.8", "0.85", "0.9", "0.95", "all_valid"]:
            for sev in ("D_GE4", "FAT"):
                d = sc[thr][sev]
                for m in key_cats[sev]:
                    w.writerow(["A", 2024, thr, sev, d["n"], m, LABEL_CN[m],
                                fnum(d["medians_pp"][m]), "", "", ""])
        ft = R["sensitivity"]["fat_count_thresholds"]
        for thr in ["0", "10", "20", "30", "50"]:
            d = ft[thr]
            for m in ["MAT_1200", "MAT_0100"]:
                w.writerow(["B", 2024, thr, "paired", "", m, LABEL_CN[m], "",
                            d["n_fat"], d["n_pairs"], fnum(d["paired_medians_pp"][m])])

    # 元数据
    meta = {
        "stage": "阶段3-Eurostat接触方式材料因子",
        "manuscript": "Manuscript_zh_v1_安全与环境学报.md",
        "created": "2026-12-26",
        "script": "_src/round013_material_agent/stage3/make_figures_zh_v1.py",
        "journal_spec": {"width_cm": 16.0, "font": "SimSun", "font_size_pt": 7.5,
                         "dpi_png": 600, "dpi_tif": 600},
        "data_sources": [
            "阶段2-Eurostat接触方式材料因子/results_stage2.json",
            "阶段2-Eurostat接触方式材料因子/matagent_panel.csv",
        ],
        "figures": [
            {"id": "图1", "file_png": "Figure1_completeness.png",
             "file_tif": "Figure1_completeness.tif", "source_csv": "Figure1_source.csv",
             "panels": "上下两栏：A 2014年（31国）；B 2024年（30国，UK缺失）；国家横轴按2024年D_GE4完整度排序，纵轴分解完整度，D_GE4圆点与FAT三角分列两侧，横虚线0.90门槛，零值国空心菱形记0",
             "values_from": "matagent_panel.csv 2014 与 2024 年各国两严重度 total/sum21/completeness/valid/zero_report；样本流与 results_stage2.json sample_flow 一致"},
            {"id": "图2", "file_png": "Figure2_2024_composition.png",
             "file_tif": "Figure2_2024_composition.tif", "source_csv": "Figure2_source.csv",
             "panels": "A 2024年D_GE4主样本（n=13）21类中位份额与四分位距；B 2024年FAT主样本（n=10）21类中位份额与四分位距",
             "values_from": "results_stage2.json composition.2024.D_GE4.main.categories 与 composition.2024.FAT.main.categories，与表2逐格一致"},
            {"id": "图3", "file_png": "Figure3_paired_difference.png",
             "file_tif": "Figure3_paired_difference.tif", "source_csv": "Figure3_source.csv",
             "panels": "A 2024年主配对（n=8）；B 2014年主配对（n=11）；点为中位差，误差线为bootstrap 95%区间，实心表示BH q<0.05",
             "values_from": "results_stage2.json paired_fat_minus_ge4.2024.main 与 2014.main，与表3逐格一致"},
            {"id": "图S1", "file_png": "FigureS1_sensitivity.png",
             "file_tif": "FigureS1_sensitivity.tif", "source_csv": "FigureS1_source.csv",
             "panels": "A 2024年完整度门槛0.80至0.95与全部valid下关键类别中位份额；B 2024年FAT计数门槛0至50下配对中位差与配对数",
             "values_from": "results_stage2.json sensitivity.completeness_thresholds 与 sensitivity.fat_count_thresholds"},
        ],
    }
    with open(OUT / "figure_sources.json", "w", encoding="utf-8") as fh:
        json.dump(meta, fh, ensure_ascii=False, indent=1)


# ================================================================== 图1
def fig1(rows):
    """2014 与 2024 年各国分解完整度（上下两栏，国家在横轴，横虚线为 0.90 门槛）。"""
    by = {(r["year"], r["geo"], r["severity"]): r for r in rows}
    geos_2014 = sorted({r["geo"] for r in rows if r["year"] == 2014})

    def key2024(g):
        r = by[(2024, g, "D_GE4")]
        if r["state"] == "missing":
            return (3, g)
        if r["state"] == "zero_report":
            return (2, g)
        return (0, -(r["completeness_pct"] or 0.0))
    order = sorted(geos_2014, key=key2024)
    xpos = {g: i for i, g in enumerate(order)}
    x = np.arange(len(order))

    fig, axes = plt.subplots(2, 1, figsize=(W_IN, 5.3), sharex=True,
                             gridspec_kw={"height_ratios": [1, 1], "hspace": 0.22})
    for ax, year, title in [(axes[0], 2014, "A. 2014年（31国）"),
                            (axes[1], 2024, "B. 2024年（30国，英国缺失）")]:
        ax.axhspan(90, 100, color="#efefef", zorder=0, lw=0)
        ax.axhline(90, color="#444444", ls="--", lw=0.9, zorder=1)
        for g in order:
            i = xpos[g]
            rd = by[(year, g, "D_GE4")]
            rf = by[(year, g, "FAT")]
            if rd["state"] == "missing":
                ax.text(i, 4.0, "无数据", fontsize=5.8, color="#999999",
                        va="bottom", ha="center", rotation=90)
                continue
            for sev, row, off, marker, col in [("D_GE4", rd, -0.17, "o", BLUE),
                                               ("FAT", rf, 0.17, "^", ORANGE)]:
                if row["state"] == "zero_report":
                    ax.plot(i + off, 0.0, marker="D", ms=3.0, mfc="white", mec=col,
                            mew=0.8, ls="none", zorder=3)
                else:
                    ax.plot(i + off, row["completeness_pct"], marker=marker, ms=3.0,
                            color=col, ls="none", zorder=3)
        ax.set_ylim(-4, 104)
        ax.set_yticks([0, 20, 40, 60, 80, 100])
        ax.set_ylabel("分解完整度（%）", labelpad=2)
        ax.set_title(title, loc="left", pad=3)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(axis="x", length=2.2, pad=1.5)

    # 2024 年低完整度标注（与正文 2.4 节一致；错开高度避免与点或门槛线重叠）
    ann = {"FR": ("4.69%", 11.0), "CH": ("36.95%", 25.0),
           "IT": ("78.05%", 68.0), "LT": ("80.40%", 94.5)}
    ax = axes[1]
    for g, (lab, ytxt) in ann.items():
        ax.annotate(lab, (xpos[g] - 0.17, by[(2024, g, "D_GE4")]["completeness_pct"]),
                    xytext=(xpos[g] + 0.5, ytxt), textcoords="data",
                    fontsize=5.6, color="#333333", ha="center", va="bottom",
                    arrowprops=dict(arrowstyle="-", color="#888888", lw=0.5,
                                    shrinkA=0, shrinkB=2))

    axes[1].set_xticks(x)
    axes[1].set_xticklabels(order, fontsize=6.2, rotation=90)
    axes[1].set_xlim(-0.8, len(order) - 0.2)
    axes[1].set_xlabel("国家（按2024年D_GE4完整度排序）", labelpad=2)

    handles = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE, markeredgecolor=BLUE,
               markersize=4, label="D_GE4（非致死4天及以上缺勤）"),
        Line2D([0], [0], marker="^", color="none", markerfacecolor=ORANGE, markeredgecolor=ORANGE,
               markersize=4, label="FAT（致死）"),
        Line2D([0], [0], marker="D", color="none", markerfacecolor="white", markeredgecolor=GREY,
               markeredgewidth=0.8, markersize=3.4, label="零值国（未上报分解，记为0）"),
        Line2D([0], [0], color="#444444", ls="--", lw=0.9, label="0.90完整度门槛"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=4, frameon=False,
               bbox_to_anchor=(0.5, -0.01), handletextpad=0.4, columnspacing=1.0)
    fig.subplots_adjust(left=0.10, right=0.995, top=0.94, bottom=0.20)
    save(fig, "Figure1_completeness")


# ================================================================== 图2
def fig2():
    cats = {sev: R["composition"]["2024"][sev]["main"]["categories"]
            for sev in ("D_GE4", "FAT")}
    order = sorted(MATS, key=lambda m: (-cats["D_GE4"][m]["median_pp"], m))
    y = np.arange(len(order))

    fig, axes = plt.subplots(1, 2, figsize=(W_IN, 4.95), sharey=True,
                             gridspec_kw={"width_ratios": [1, 1], "wspace": 0.10})
    for ax, sev, col, title in [
        (axes[0], "D_GE4", BLUE, "A. D_GE4（n=13）"),
        (axes[1], "FAT", ORANGE, "B. FAT（n=10）"),
    ]:
        med = [cats[sev][m]["median_pp"] for m in order]
        q1 = [cats[sev][m]["q1_pp"] for m in order]
        q3 = [cats[sev][m]["q3_pp"] for m in order]
        ax.barh(y, med, color=col, height=0.64, alpha=0.86, zorder=2)
        ax.errorbar(med, y, xerr=[np.array(med) - np.array(q1), np.array(q3) - np.array(med)],
                    fmt="none", ecolor="#333333", elinewidth=0.6, capsize=1.8, zorder=3)
        for i in range(len(order)):
            xt = max(med[i], q3[i]) + 0.9
            ax.text(xt, i, f"{med[i]:.2f}", va="center", ha="left", fontsize=6.2, color="#333333")
        ax.set_xlim(0, 36)
        ax.set_xticks([0, 10, 20, 30])
        ax.set_xlabel("2024年中位份额（%；误差线为四分位距）", labelpad=2)
        ax.set_title(title, loc="left", pad=4)
        ax.set_ylim(-0.7, len(order) - 0.3)
        ax.invert_yaxis()
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(axis="y", pad=1.5)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels([LABEL_CN[m] for m in order], fontsize=6.5)
    axes[1].tick_params(axis="y", left=False)
    fig.tight_layout(pad=0.3, w_pad=0.6)
    save(fig, "Figure2_2024_composition")


# ================================================================== 图3
def fig3():
    pm = {yr: R["paired_fat_minus_ge4"][yr]["main"] for yr in ("2024", "2014")}
    order = sorted(MATS, key=lambda m: (-pm["2024"]["categories"][m]["median_pp"], m))
    y = np.arange(len(order))

    fig, axes = plt.subplots(1, 2, figsize=(W_IN, 4.95), sharey=True,
                             gridspec_kw={"width_ratios": [1, 1], "wspace": 0.12})
    for ax, yr, title in [
        (axes[0], "2024", "A. 2024年主配对（n=8对）"),
        (axes[1], "2014", "B. 2014年主配对（n=11对）"),
    ]:
        cats = pm[yr]["categories"]
        ax.axvline(0, color="black", lw=0.8, zorder=1)
        for i, m in enumerate(order):
            v = cats[m]
            col = BLUE if v["median_pp"] > 0 else ORANGE
            filled = v["bh_q_wilcoxon"] < 0.05
            ax.plot([v["boot_ci_low_pp"], v["boot_ci_high_pp"]], [i, i], color=col if filled else "#9a9a9a",
                    lw=1.1 if filled else 0.9, zorder=2)
            ax.plot(v["median_pp"], i, marker="o", ms=3.6,
                    mfc=col if filled else "white", mec=col, mew=0.9, ls="none", zorder=3)
            ax.text(26.5, i, f"{v['median_pp']:.2f}", va="center", ha="left",
                    fontsize=6.0, color="#333333")
        ax.text(26.5, -1.15, "中位差", fontsize=6.2, ha="left", va="center", color="#333333")
        ax.set_xlim(-20, 35)
        ax.set_xticks([-20, -10, 0, 10, 20])
        ax.set_xlabel("致死减非致死配对中位差（百分点；95%区间）", labelpad=2)
        ax.set_title(title, loc="left", pad=4)
        ax.set_ylim(len(order) - 0.4, -1.75)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(axis="y", pad=1.5)
        h = [Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE,
                    markeredgecolor=BLUE, markersize=3.6, label="实心：BH q<0.05"),
             Line2D([0], [0], marker="o", color="none", markerfacecolor="white",
                    markeredgecolor="#555555", markersize=3.6, label="空心：BH q≥0.05")]
        ax.legend(handles=h, loc="upper left", frameon=False, fontsize=5.9,
                  handletextpad=0.3, borderaxespad=0.3)

    axes[0].set_yticks(y)
    axes[0].set_yticklabels([LABEL_CN[m] for m in order], fontsize=6.5)
    axes[1].tick_params(axis="y", left=False)
    fig.tight_layout(pad=0.3, w_pad=0.6)
    save(fig, "Figure3_paired_difference")


# ================================================================== 图S1
def figS1():
    sc = R["sensitivity"]["completeness_thresholds"]
    thrs = ["0.8", "0.85", "0.9", "0.95", "all_valid"]
    x = np.arange(len(thrs))
    fig, axes = plt.subplots(1, 2, figsize=(W_IN, 3.3),
                             gridspec_kw={"width_ratios": [1.15, 1.0], "wspace": 0.30})
    ax = axes[0]
    series = [
        ("D_GE4", "MAT_0100", BLUE, "-", "o", "D_GE4 地面层构筑物"),
        ("D_GE4", "MAT_1400", BLUE, "--", "s", "D_GE4 物料碎片与粉尘"),
        ("FAT", "MAT_1200", ORANGE, "-", "o", "FAT 陆地车辆"),
        ("FAT", "MAT_0100", ORANGE, "--", "s", "FAT 地面层构筑物"),
    ]
    for sev, m, col, ls, mk, lab in series:
        ys = [sc[t][sev]["medians_pp"][m] for t in thrs]
        ax.plot(x, ys, color=col, ls=ls, marker=mk, ms=3.2, lw=1.0, label=lab, zorder=3)
    n_d = [sc[t]["D_GE4"]["n"] for t in thrs]
    n_f = [sc[t]["FAT"]["n"] for t in thrs]
    ax.set_xticks(x)
    ax.set_xticklabels([f"{'全部' if t == 'all_valid' else t}\n{n_d[i]}/{n_f[i]}"
                        for i, t in enumerate(thrs)], fontsize=6.4)
    ax.set_ylim(0, 36)
    ax.set_yticks([0, 10, 20, 30])
    ax.set_xlabel("完整度门槛（下方为D_GE4/FAT国家数）", labelpad=2)
    ax.set_ylabel("2024年中位份额（%）", labelpad=2)
    ax.set_title("A. 完整度门槛敏感性", loc="left", pad=4)
    ax.legend(loc="upper right", frameon=False, ncol=2, fontsize=5.8,
              handlelength=1.8, columnspacing=0.8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(pad=1.5)

    ax = axes[1]
    ft = R["sensitivity"]["fat_count_thresholds"]
    fthrs = ["0", "10", "20", "30", "50"]
    xf = np.arange(len(fthrs))
    for m, col, ls, mk, lab in [("MAT_1200", BLUE, "-", "o", "陆地车辆"),
                                ("MAT_0100", ORANGE, "--", "s", "地面层构筑物")]:
        ys = [ft[t]["paired_medians_pp"][m] for t in fthrs]
        ax.plot(xf, ys, color=col, ls=ls, marker=mk, ms=3.2, lw=1.0, label=lab, zorder=3)
    ax.axhline(0, color="#888888", lw=0.7, zorder=1)
    npairs = [ft[t]["n_pairs"] for t in fthrs]
    nfat = [ft[t]["n_fat"] for t in fthrs]
    ax.set_xticks(xf)
    ax.set_xticklabels(fthrs, fontsize=6.8)
    ax.set_ylim(-20, 24)
    ax.set_yticks([-20, -10, 0, 10, 20])
    ax.set_xlabel("FAT计数门槛（起）\n配对对数：" + "、".join(map(str, npairs)) +
                  "；FAT国家数：" + "、".join(map(str, nfat)), labelpad=2)
    ax.set_ylabel("配对中位差（百分点）", labelpad=2)
    ax.set_title("B. FAT计数门槛敏感性", loc="left", pad=4)
    ax.legend(loc="center left", bbox_to_anchor=(0.01, 0.50), frameon=False, fontsize=6.0)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(pad=1.5)
    fig.tight_layout(pad=0.3, w_pad=0.5)
    save(fig, "FigureS1_sensitivity")


if __name__ == "__main__":
    rows = check_all()
    write_source_csvs(rows)
    fig1(rows)
    fig2()
    fig3()
    figS1()
    print("Figures and source CSVs written to", OUT)
    for p in sorted(OUT.iterdir()):
        print(" ", p.name, p.stat().st_size)
