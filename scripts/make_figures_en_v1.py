# -*- coding: utf-8 -*-
"""round-013 候选 2（Eurostat ESAW 接触方式材料因子 hsw_ph3_09，改投 IAOEH）
From the verified stage-3 source CSVs (figures/Figure1_source.csv, Figure2_source.csv,
Figure3_source.csv, FigureS1_source.csv) redraw the four figures with English labels
for the IAOEH English Original Article (Manuscript_en_v1_IAOEH.md), 600 dpi PNG + TIFF.

Design mirrors the Chinese set (make_figures_zh_v1.py) so that every plotted value is
byte-for-byte the same numeric series; only labels, legends and titles are translated.

Output: 论文流水线/阶段3-Eurostat接触方式材料因子/figures_en_v1/
  Figure1_completeness.png/.tif, Figure1_source.csv
  Figure2_2024_composition.png/.tif, Figure2_source.csv
  Figure3_paired_difference.png/.tif, Figure3_source.csv
  FigureS1_sensitivity.png/.tif, FigureS1_source.csv
  figure_sources.json, figure_captions_en.md
"""
import csv
import hashlib
import json
import sys
import textwrap
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = BASE / "阶段3-Eurostat接触方式材料因子"
SRC = S3 / "figures"
OUT = S3 / "figures_en_v1"
OUT.mkdir(exist_ok=True)

MATS = [f"MAT_{i:02d}00" for i in [1, 2, 3, 4, 5, 6, 7, 8, 9]] + \
       [f"MAT_{i}00" for i in range(10, 20)] + ["MAT_2000", "MAT_9900"]
assert len(MATS) == 21

# English category labels exactly as in Manuscript_en_v1_IAOEH.md Table 2
LABEL_EN = {
    "MAT_0100": "Buildings and surfaces at ground level",
    "MAT_0200": "Buildings and surfaces above ground level",
    "MAT_0300": "Buildings and surfaces below ground level",
    "MAT_0400": "Supply and distribution systems for materials",
    "MAT_0500": "Motors and energy transmission and storage systems",
    "MAT_0600": "Non-powered hand tools",
    "MAT_0700": "Hand-held or hand-guided mechanical tools",
    "MAT_0800": "Hand tools, power source unspecified",
    "MAT_0900": "Portable or mobile machines and equipment",
    "MAT_1000": "Fixed machines and equipment",
    "MAT_1100": "Conveying, transport and storage systems",
    "MAT_1200": "Land vehicles",
    "MAT_1300": "Other transport vehicles",
    "MAT_1400": "Materials, objects, products, machine components, debris and dust",
    "MAT_1500": "Chemical, explosive, radioactive and biological substances",
    "MAT_1600": "Safety devices and equipment",
    "MAT_1700": "Office, personal and sports equipment, weapons and appliances",
    "MAT_1800": "Living organisms and human beings",
    "MAT_1900": "Bulk waste",
    "MAT_2000": "Physical phenomena and natural elements",
    "MAT_9900": "Other material agents",
}
assert set(LABEL_EN) == set(MATS)

BLUE = "#2166ac"
ORANGE = "#d95f02"
GREY = "#666666"
W_IN = 17.0 / 2.54  # full-page width 170 mm (Springer 174 mm limit)

plt.rcParams.update({
    "font.family": "Arial",
    "font.sans-serif": ["Arial", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "font.size": 7.5,
    "axes.titlesize": 7.8,
    "axes.labelsize": 7.3,
    "xtick.labelsize": 7.0,
    "ytick.labelsize": 6.4,
    "legend.fontsize": 6.4,
    "figure.dpi": 150,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "mathtext.default": "regular",
})


def wrap(lbl, width=42):
    return "\n".join(textwrap.wrap(lbl, width=width, break_long_words=False))


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def save(fig, stem):
    png = OUT / (stem + ".png")
    tif = OUT / (stem + ".tif")
    fig.savefig(png, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02)
    fig.savefig(tif, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02)
    plt.close(fig)
    # flatten RGBA to RGB on white ground; TIFF with LZW compression for journal submission
    for path in (png, tif):
        im = Image.open(path)
        if im.mode == "RGBA":
            bg = Image.new("RGB", im.size, (255, 255, 255))
            bg.paste(im, mask=im.split()[3])
            im = bg
        else:
            im = im.convert("RGB")
        if path.suffix == ".tif":
            im.save(path, dpi=(600, 600), compression="tiff_lzw")
        else:
            im.save(path, dpi=(600, 600), optimize=True)


def read_csv(name):
    with open(SRC / name, encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


F1 = read_csv("Figure1_source.csv")
F2 = read_csv("Figure2_source.csv")
F3 = read_csv("Figure3_source.csv")
FS1 = read_csv("FigureS1_source.csv")

# ============================================================== numeric integrity
def check_source():
    # Figure 1 rows: 2 years x 31 countries x 2 severities
    assert len(F1) == 124, len(F1)
    by = {(int(r["year"]), r["geo"], r["severity"]): r for r in F1}
    assert len(by) == 124
    # key completeness values (table 1 / section 3.1)
    for (yr, geo, sev, val) in [
        (2024, "FR", "D_GE4", 4.6941), (2024, "CH", "D_GE4", 36.948),
        (2024, "IT", "D_GE4", 78.0529), (2024, "LT", "D_GE4", 80.3958),
        (2014, "AT", "D_GE4", 92.5433),
    ]:
        got = float(by[(yr, geo, sev)]["completeness_pct"])
        assert abs(got - val) < 5e-4, (yr, geo, sev, got, val)
    # main samples: 2014 D_GE4 16 / FAT 13 ; 2024 D_GE4 13 / FAT 10
    for (yr, sev, exp) in [(2014, "D_GE4", 16), (2014, "FAT", 13),
                           (2024, "D_GE4", 13), (2024, "FAT", 10)]:
        n = sum(1 for g in {r["geo"] for r in F1} if by[(yr, g, sev)]["in_main_sample"] == "1")
        assert n == exp, (yr, sev, n, exp)
    # Figure 2: 42 rows, key medians identical to Table 2 / section 3.2
    assert len(F2) == 42, len(F2)
    k2 = {(r["severity"], r["matagent"]): r for r in F2}
    assert len(k2) == 42
    assert abs(float(k2[("D_GE4", "MAT_0100")]["median_pct"]) - 28.00) < 1e-9
    assert abs(float(k2[("D_GE4", "MAT_1400")]["median_pct"]) - 17.80) < 1e-9
    assert abs(float(k2[("D_GE4", "MAT_0200")]["median_pct"]) - 8.42) < 1e-9
    assert abs(float(k2[("D_GE4", "MAT_1100")]["median_pct"]) - 8.38) < 1e-9
    assert abs(float(k2[("D_GE4", "MAT_0600")]["median_pct"]) - 6.55) < 1e-9
    assert abs(float(k2[("FAT", "MAT_1200")]["median_pct"]) - 23.08) < 1e-9
    assert abs(float(k2[("FAT", "MAT_0100")]["median_pct"]) - 15.25) < 1e-9
    assert abs(float(k2[("FAT", "MAT_1400")]["median_pct"]) - 9.37) < 1e-9
    # Figure 3: 42 rows, key paired differences and BH q identical to Table 3 / 3.3
    assert len(F3) == 42, len(F3)
    k3 = {(r["year"], r["matagent"]): r for r in F3}
    assert len(k3) == 42
    r = k3[("2024", "MAT_1200")]
    assert abs(float(r["median_pp"]) - 15.98) < 1e-9
    assert abs(float(r["boot_ci_low_pp"]) - 12.06) < 1e-9
    assert abs(float(r["boot_ci_high_pp"]) - 23.78) < 1e-9
    assert abs(float(r["bh_q_wilcoxon"]) - 0.0363) < 1e-4
    assert abs(float(k3[("2024", "MAT_0100")]["median_pp"]) + 12.17) < 1e-9
    assert abs(float(k3[("2024", "MAT_1400")]["median_pp"]) + 8.32) < 1e-9
    assert abs(float(k3[("2024", "MAT_0900")]["median_pp"]) - 4.29) < 1e-9
    assert abs(float(k3[("2014", "MAT_1200")]["median_pp"]) - 21.63) < 1e-9
    assert k3[("2024", "MAT_1200")]["n_pairs"] == "8"
    assert k3[("2014", "MAT_1200")]["n_pairs"] == "11"
    # Figure S1: 50 rows = 5 thresholds x 2 severities x 4 categories + 5 x 2 categories
    assert len(FS1) == 50, len(FS1)
    a = {(r["threshold"], r["severity"], r["matagent"]): r for r in FS1 if r["panel"] == "A"}
    b = {(r["threshold"], r["matagent"]): r for r in FS1 if r["panel"] == "B"}
    assert len(a) == 40 and len(b) == 10
    assert abs(float(a[("0.8", "D_GE4", "MAT_0100")]["median_pct"]) - 28.33) < 1e-9
    assert abs(float(a[("all_valid", "FAT", "MAT_1200")]["median_pct"]) - 23.08) < 1e-9
    assert abs(float(b[("0", "MAT_1200")]["paired_median_pp"]) - 16.97) < 1e-9
    assert abs(float(b[("20", "MAT_0100")]["paired_median_pp"]) + 12.17) < 1e-9
    assert b[("0", "MAT_1200")]["n_pairs"] == "11" and b[("0", "MAT_1200")]["n_fat"] == "13"
    assert b[("50", "MAT_1200")]["n_pairs"] == "7" and b[("50", "MAT_1200")]["n_fat"] == "9"


# ============================================================== source CSVs (EN)
def write_csvs():
    with open(OUT / "Figure1_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(F1[0].keys()))
        w.writeheader()
        w.writerows(F1)

    with open(OUT / "Figure2_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        cols = ["year", "severity", "n", "matagent", "label_en", "median_pct", "q1_pct", "q3_pct", "median_rank"]
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in F2:
            w.writerow({**{c: r[c] for c in cols if c != "label_en"}, "label_en": LABEL_EN[r["matagent"]]})

    with open(OUT / "Figure3_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        cols = ["year", "n_pairs", "matagent", "label_en", "median_pp", "q1_pp", "q3_pp",
                "boot_ci_low_pp", "boot_ci_high_pp", "n_positive", "n_negative",
                "wilcoxon_p", "bh_q_wilcoxon", "sign_test_p", "perm_mean_p", "ci_excludes_zero", "q_lt_05"]
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in F3:
            w.writerow({**{c: r[c] for c in cols if c != "label_en"}, "label_en": LABEL_EN[r["matagent"]]})

    with open(OUT / "FigureS1_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        cols = ["panel", "year", "threshold", "severity", "n_countries", "matagent", "label_en",
                "median_pct", "n_fat", "n_pairs", "paired_median_pp"]
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in FS1:
            w.writerow({**{c: r[c] for c in cols if c != "label_en"}, "label_en": LABEL_EN[r["matagent"]]})

    # round-trip check: numeric columns identical to the Chinese source CSVs
    for zh_name, en_name, drop in [
        ("Figure1_source.csv", "Figure1_source.csv", set()),
        ("Figure2_source.csv", "Figure2_source.csv", {"label_cn", "label_en"}),
        ("Figure3_source.csv", "Figure3_source.csv", {"label_cn", "label_en"}),
        ("FigureS1_source.csv", "FigureS1_source.csv", {"label_cn", "label_en"}),
    ]:
        zh = read_csv(zh_name)
        with open(OUT / en_name, encoding="utf-8-sig") as fh:
            en = list(csv.DictReader(fh))
        assert len(zh) == len(en), (zh_name, len(zh), len(en))
        for rz, re in zip(zh, en):
            for k in rz:
                if k in drop:
                    continue
                assert rz[k] == re.get(k), (zh_name, k, rz[k], re.get(k))


# ============================================================== Figure 1
def fig1():
    by = {(int(r["year"]), r["geo"], r["severity"]): r for r in F1}
    geos_2014 = sorted({r["geo"] for r in F1 if int(r["year"]) == 2014})

    def key2024(g):
        r = by[(2024, g, "D_GE4")]
        if r["state"] == "missing":
            return (3, g)
        if r["state"] == "zero_report":
            return (2, g)
        return (0, -(float(r["completeness_pct"]) or 0.0))
    order = sorted(geos_2014, key=key2024)
    xpos = {g: i for i, g in enumerate(order)}
    x = np.arange(len(order))

    fig, axes = plt.subplots(2, 1, figsize=(W_IN, 5.5), sharex=True,
                             gridspec_kw={"height_ratios": [1, 1], "hspace": 0.22})
    for ax, year, title in [
        (axes[0], 2014, "A. 2014 (31 countries)"),
        (axes[1], 2024, "B. 2024 (30 countries; United Kingdom missing)"),
    ]:
        ax.axhspan(90, 100, color="#efefef", zorder=0, lw=0)
        ax.axhline(90, color="#444444", ls="--", lw=0.9, zorder=1)
        for g in order:
            i = xpos[g]
            rd = by[(year, g, "D_GE4")]
            rf = by[(year, g, "FAT")]
            if rd["state"] == "missing":
                ax.text(i, 4.0, "No data", fontsize=5.8, color="#999999",
                        va="bottom", ha="center", rotation=90)
                continue
            for sev, row, off, marker, col in [("D_GE4", rd, -0.17, "o", BLUE),
                                               ("FAT", rf, 0.17, "^", ORANGE)]:
                if row["state"] == "zero_report":
                    ax.plot(i + off, 0.0, marker="D", ms=3.0, mfc="white", mec=col,
                            mew=0.8, ls="none", zorder=3)
                else:
                    ax.plot(i + off, float(row["completeness_pct"]), marker=marker, ms=3.0,
                            color=col, ls="none", zorder=3)
        ax.set_ylim(-4, 104)
        ax.set_yticks([0, 20, 40, 60, 80, 100])
        ax.set_ylabel("Decomposition completeness (%)", labelpad=2)
        ax.set_title(title, loc="left", pad=3)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(axis="x", length=2.2, pad=1.5)

    ann = {"FR": ("4.69%", 11.0), "CH": ("36.95%", 25.0),
           "IT": ("78.05%", 68.0), "LT": ("80.40%", 94.5)}
    ax = axes[1]
    for g, (lab, ytxt) in ann.items():
        ax.annotate(lab, (xpos[g] - 0.17, float(by[(2024, g, "D_GE4")]["completeness_pct"])),
                    xytext=(xpos[g] + 0.5, ytxt), textcoords="data",
                    fontsize=5.8, color="#333333", ha="center", va="bottom",
                    arrowprops=dict(arrowstyle="-", color="#888888", lw=0.5,
                                    shrinkA=0, shrinkB=2))

    axes[1].set_xticks(x)
    axes[1].set_xticklabels(order, fontsize=6.4, rotation=90)
    axes[1].set_xlim(-0.8, len(order) - 0.2)
    axes[1].set_xlabel("Country (ordered by 2024 D_GE4 completeness)", labelpad=2)

    handles = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE, markeredgecolor=BLUE,
               markersize=4, label="D_GE4 (non-fatal, \u22654 days of absence)"),
        Line2D([0], [0], marker="^", color="none", markerfacecolor=ORANGE, markeredgecolor=ORANGE,
               markersize=4, label="FAT (fatal)"),
        Line2D([0], [0], marker="D", color="none", markerfacecolor="white", markeredgecolor=GREY,
               markeredgewidth=0.8, markersize=3.4, label="Zero-reporting country (= 0)"),
        Line2D([0], [0], color="#444444", ls="--", lw=0.9, label="0.90 completeness threshold"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=4, frameon=False,
               bbox_to_anchor=(0.5, -0.01), handletextpad=0.4, columnspacing=0.9)
    fig.subplots_adjust(left=0.095, right=0.995, top=0.94, bottom=0.20)
    save(fig, "Figure1_completeness")


# ============================================================== Figure 2
def fig2():
    k2 = {(r["severity"], r["matagent"]): r for r in F2}
    order = sorted(MATS, key=lambda m: (-float(k2[("D_GE4", m)]["median_pct"]), m))
    y = np.arange(len(order))
    fig, axes = plt.subplots(1, 2, figsize=(W_IN, 6.4), sharey=True,
                             gridspec_kw={"width_ratios": [1, 1], "wspace": 0.08})
    for ax, sev, col, title in [
        (axes[0], "D_GE4", BLUE, "A. D_GE4 (n = 13)"),
        (axes[1], "FAT", ORANGE, "B. FAT (n = 10)"),
    ]:
        med = [float(k2[(sev, m)]["median_pct"]) for m in order]
        q1 = [float(k2[(sev, m)]["q1_pct"]) for m in order]
        q3 = [float(k2[(sev, m)]["q3_pct"]) for m in order]
        ax.barh(y, med, color=col, height=0.64, alpha=0.86, zorder=2)
        ax.errorbar(med, y, xerr=[np.array(med) - np.array(q1), np.array(q3) - np.array(med)],
                    fmt="none", ecolor="#333333", elinewidth=0.6, capsize=1.8, zorder=3)
        for i in range(len(order)):
            xt = max(med[i], q3[i]) + 0.9
            ax.text(xt, i, f"{med[i]:.2f}", va="center", ha="left", fontsize=6.2, color="#333333")
        ax.set_xlim(0, 36)
        ax.set_xticks([0, 10, 20, 30])
        ax.set_xlabel("2024 median share (%; error bars: IQR)", labelpad=2)
        ax.set_title(title, loc="left", pad=4)
        ax.set_ylim(-0.7, len(order) - 0.3)
        ax.invert_yaxis()
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(axis="y", pad=1.5)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels([wrap(LABEL_EN[m], 42) for m in order], fontsize=6.2)
    axes[1].tick_params(axis="y", left=False)
    fig.subplots_adjust(left=0.355, right=0.995, top=0.955, bottom=0.095)
    save(fig, "Figure2_2024_composition")


# ============================================================== Figure 3
def fig3():
    k3 = {(r["year"], r["matagent"]): r for r in F3}
    order = sorted(MATS, key=lambda m: (-float(k3[("2024", m)]["median_pp"]), m))
    y = np.arange(len(order))
    fig, axes = plt.subplots(1, 2, figsize=(W_IN, 6.4), sharey=True,
                             gridspec_kw={"width_ratios": [1, 1], "wspace": 0.10})
    for ax, yr, title in [
        (axes[0], "2024", "A. 2024 main pairs (n = 8 pairs)"),
        (axes[1], "2014", "B. 2014 main pairs (n = 11 pairs)"),
    ]:
        ax.axvline(0, color="black", lw=0.8, zorder=1)
        for i, m in enumerate(order):
            v = k3[(yr, m)]
            med = float(v["median_pp"])
            col = BLUE if med > 0 else ORANGE
            filled = float(v["bh_q_wilcoxon"]) < 0.05
            ax.plot([float(v["boot_ci_low_pp"]), float(v["boot_ci_high_pp"])], [i, i],
                    color=col if filled else "#9a9a9a", lw=1.1 if filled else 0.9, zorder=2)
            ax.plot(med, i, marker="o", ms=3.6,
                    mfc=col if filled else "white", mec=col, mew=0.9, ls="none", zorder=3)
            ax.text(34.4, i, f"{med:.2f}", va="center", ha="right", fontsize=6.0, color="#333333")
        ax.text(34.4, -1.15, "Median", fontsize=6.2, ha="right", va="center", color="#333333")
        ax.set_xlim(-20, 35)
        ax.set_xticks([-20, -10, 0, 10, 20])
        ax.set_title(title, loc="left", pad=4)
        ax.set_ylim(len(order) - 0.4, -1.75)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(axis="y", pad=1.5)
        h = [Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE,
                    markeredgecolor=BLUE, markersize=3.6, label="Filled: BH q < 0.05"),
             Line2D([0], [0], marker="o", color="none", markerfacecolor="white",
                    markeredgecolor="#555555", markersize=3.6, label="Open: BH q \u2265 0.05")]
        ax.legend(handles=h, loc="upper left", frameon=False, fontsize=5.9,
                  handletextpad=0.3, borderaxespad=0.3)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels([wrap(LABEL_EN[m], 42) for m in order], fontsize=6.2)
    axes[1].tick_params(axis="y", left=False)
    fig.subplots_adjust(left=0.355, right=0.995, top=0.955, bottom=0.115)
    fig.text(0.675, 0.012,
             "Within-country-year paired difference: FAT minus D_GE4 (percentage points; 95% interval)",
             ha="center", va="bottom", fontsize=7.3)
    save(fig, "Figure3_paired_difference")


# ============================================================== Figure S1
def figS1():
    a = {(r["threshold"], r["severity"], r["matagent"]): r for r in FS1 if r["panel"] == "A"}
    b = {(r["threshold"], r["matagent"]): r for r in FS1 if r["panel"] == "B"}
    thrs = ["0.8", "0.85", "0.9", "0.95", "all_valid"]
    x = np.arange(len(thrs))
    fig, axes = plt.subplots(1, 2, figsize=(W_IN, 3.5),
                             gridspec_kw={"width_ratios": [1.15, 1.0], "wspace": 0.30})
    ax = axes[0]
    series = [
        ("D_GE4", "MAT_0100", BLUE, "-", "o", "D_GE4 ground-level buildings"),
        ("D_GE4", "MAT_1400", BLUE, "--", "s", "D_GE4 materials and debris"),
        ("FAT", "MAT_1200", ORANGE, "-", "o", "FAT land vehicles"),
        ("FAT", "MAT_0100", ORANGE, "--", "s", "FAT ground-level buildings"),
    ]
    for sev, m, col, ls, mk, lab in series:
        ys = [float(a[(t, sev, m)]["median_pct"]) for t in thrs]
        ax.plot(x, ys, color=col, ls=ls, marker=mk, ms=3.2, lw=1.0, label=lab, zorder=3)
    n_d = [a[(t, "D_GE4", "MAT_0100")]["n_countries"] for t in thrs]
    n_f = [a[(t, "FAT", "MAT_1200")]["n_countries"] for t in thrs]
    ax.set_xticks(x)
    ax.set_xticklabels([f"{'All' if t == 'all_valid' else t}\n{n_d[i]}/{n_f[i]}"
                        for i, t in enumerate(thrs)], fontsize=6.4)
    ax.set_ylim(0, 36)
    ax.set_yticks([0, 10, 20, 30])
    ax.set_xlabel("Completeness threshold (D_GE4/FAT country counts below)", labelpad=2)
    ax.set_ylabel("2024 median share (%)", labelpad=2)
    ax.set_title("A. Completeness threshold sensitivity", loc="left", pad=4)
    ax.legend(loc="upper right", frameon=False, ncol=2, fontsize=5.6,
              handlelength=1.8, columnspacing=0.7)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(pad=1.5)

    ax = axes[1]
    fthrs = ["0", "10", "20", "30", "50"]
    xf = np.arange(len(fthrs))
    for m, col, ls, mk, lab in [("MAT_1200", BLUE, "-", "o", "Land vehicles"),
                                ("MAT_0100", ORANGE, "--", "s", "Ground-level buildings")]:
        ys = [float(b[(t, m)]["paired_median_pp"]) for t in fthrs]
        ax.plot(xf, ys, color=col, ls=ls, marker=mk, ms=3.2, lw=1.0, label=lab, zorder=3)
    ax.axhline(0, color="#888888", lw=0.7, zorder=1)
    npairs = [b[(t, "MAT_1200")]["n_pairs"] for t in fthrs]
    nfat = [b[(t, "MAT_1200")]["n_fat"] for t in fthrs]
    ax.set_xticks(xf)
    ax.set_xticklabels(fthrs, fontsize=6.8)
    ax.set_ylim(-20, 24)
    ax.set_yticks([-20, -10, 0, 10, 20])
    ax.set_xlabel("FAT count threshold (accidents)\n"
                  "Pairs: " + "/".join(npairs) + "; FAT countries: " + "/".join(nfat), labelpad=2, fontsize=6.6)
    ax.set_ylabel("Paired median difference (pp)", labelpad=2)
    ax.set_title("B. FAT count threshold sensitivity", loc="left", pad=4)
    ax.legend(loc="center left", bbox_to_anchor=(0.01, 0.50), frameon=False, fontsize=6.0)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(pad=1.5)
    fig.subplots_adjust(left=0.085, right=0.995, top=0.90, bottom=0.19)
    save(fig, "FigureS1_sensitivity")


# ============================================================== captions / metadata
CAPTIONS = """# Figure captions (English, IAOEH Original Article)

**Fig. 1** Decomposition completeness by country, 2014 and 2024 (D_GE4 and FAT). Horizontal line: 0.90 threshold. Zero-reporting countries are marked 0. Source data: Figure1_source.csv.

**Fig. 2** Median shares of the 21 material-agent categories in the 2024 main samples: Panel A, D_GE4 (n = 13), Panel B, FAT (n = 10). Source data: Figure2_source.csv.

**Fig. 3** Within-country-year paired difference between fatal and non-fatal shares, 2024 main pairs (n = 8) and 2014 main pairs (n = 11). Points and intervals are medians and bootstrap 95% intervals. Source data: Figure3_source.csv.

**Supplementary Fig. S1** Sensitivity of the 2024 results to the completeness threshold and the fatal-count threshold. A: median share of four key material-agent categories at completeness thresholds 0.80 to 0.95 and in all valid countries (country counts D_GE4/FAT below the axis). B: paired median difference for land vehicles and ground-level buildings and surfaces across FAT count thresholds of 0, 10, 20, 30 and 50 accidents (numbers of pairs and FAT countries below the axis). Source data: FigureS1_source.csv.
"""


def write_meta():
    (OUT / "figure_captions_en.md").write_text(CAPTIONS, encoding="utf-8")
    figs = []
    for stem, desc in [
        ("Figure1_completeness",
         "Completeness by country, 2014 (31 countries) and 2024 (30 countries, UK missing); D_GE4 circles and FAT triangles offset; dashed line at 0.90; zero-reporting countries shown as open diamonds at 0; lowest 2024 D_GE4 values annotated (FR, CH, IT, LT)."),
        ("Figure2_2024_composition",
         "2024 main samples, Panel A D_GE4 (n = 13) and Panel B FAT (n = 10); 21 material-agent categories ordered by D_GE4 median share; bars are medians with IQR error bars and printed median values."),
        ("Figure3_paired_difference",
         "Within-country-year FAT minus D_GE4 paired differences, Panel A 2024 main pairs (n = 8) and Panel B 2014 main pairs (n = 11); points are medians, lines are bootstrap 95% intervals, filled markers BH q < 0.05; categories ordered by 2024 median difference; medians printed at right."),
        ("FigureS1_sensitivity",
         "2024 sensitivity. A: completeness thresholds 0.80 to 0.95 and all valid countries for four key categories. B: FAT count thresholds 0 to 50 for land vehicles and ground-level buildings and surfaces."),
    ]:
        png = OUT / (stem + ".png")
        tif = OUT / (stem + ".tif")
        im_p, im_t = Image.open(png), Image.open(tif)
        assert im_p.size == im_t.size, (stem, im_p.size, im_t.size)
        assert im_p.mode == "RGB" and im_t.mode == "RGB"
        dpi_p = im_p.info.get("dpi", (0, 0))
        dpi_t = im_t.info.get("dpi", (0, 0))
        assert abs(dpi_p[0] - 600) < 0.6 and abs(dpi_p[1] - 600) < 0.6, (stem, dpi_p)
        assert abs(dpi_t[0] - 600) < 0.6 and abs(dpi_t[1] - 600) < 0.6, (stem, dpi_t)
        figs.append({
            "stem": stem, "png": png.name, "tif": tif.name,
            "source_csv": stem.split("_")[0] + "_source.csv" if not stem.startswith("FigureS") else "FigureS1_source.csv",
            "width_px": im_p.size[0], "height_px": im_p.size[1],
            "dpi": 600, "mode": "RGB",
            "png_sha256": sha256(png), "tif_sha256": sha256(tif),
            "png_bytes": png.stat().st_size, "tif_bytes": tif.stat().st_size,
            "description": desc,
        })
    meta = {
        "stage": "阶段3-Eurostat接触方式材料因子",
        "purpose": "English figures for Manuscript_en_v1_IAOEH.md (IAOEH Original Article)",
        "created": "2026-12-27",
        "script": "_src/round013_material_agent/en_v1/make_figures_en_v1.py",
        "font": "Arial", "base_font_size_pt": 7.5,
        "width_cm": 17.0, "dpi_png": 600, "dpi_tif": 600,
        "source_csv_dir": "figures (Chinese v1 source CSVs; numeric columns identical, labels translated)",
        "label_source": "Manuscript_en_v1_IAOEH.md Table 2",
        "figures": figs,
    }
    (OUT / "figure_sources.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print("meta written", len(figs), "figures")
    for f in figs:
        print(" ", f["stem"], f["width_px"], "x", f["height_px"], "px;", f["png_bytes"], "bytes PNG;", f["tif_bytes"], "bytes TIF")


if __name__ == "__main__":
    check_source()
    write_csvs()
    fig1()
    fig2()
    fig3()
    figS1()
    write_meta()
    print("English figures written to", OUT)
