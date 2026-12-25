# -*- coding: utf-8 -*-
"""round-013 候选 2 中文投稿图件 v1 独立核验：
逐格解析 Manuscript_zh_v1_安全与环境学报.md 表2、表3，与阶段 2 results_stage2.json、
matagent_panel.csv 及 figures/ 下 4 个源数据 CSV 比对，并核对图像 600 dpi 与尺寸。
结果写 verify_figures_zh_v1.json 与 verify_figures_zh_v1_out.txt。
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-Eurostat接触方式材料因子"
S3 = BASE / "阶段3-Eurostat接触方式材料因子"
FIG = S3 / "figures"
MD = S3 / "Manuscript_zh_v1_安全与环境学报.md"
SC = Path(__file__).resolve().parent

CHECKS = []
FAILS = []


def check(cond, name, detail=""):
    CHECKS.append(name)
    if not cond:
        FAILS.append({"check": name, "detail": str(detail)})
    return cond


def norm_num(s):
    return float(s.replace("−", "-").replace("–", "-").replace("—", "-").strip())


with open(S2 / "results_stage2.json", encoding="utf-8") as fh:
    R = json.load(fh)
md_text = MD.read_text(encoding="utf-8")
md_sha = hashlib.sha256(MD.read_bytes()).hexdigest()

MATS = ["MAT_0100", "MAT_0200", "MAT_0300", "MAT_0400", "MAT_0500", "MAT_0600",
        "MAT_0700", "MAT_0800", "MAT_0900", "MAT_1000", "MAT_1100", "MAT_1200",
        "MAT_1300", "MAT_1400", "MAT_1500", "MAT_1600", "MAT_1700", "MAT_1800",
        "MAT_1900", "MAT_2000", "MAT_9900"]
LABEL_CN = {
    "MAT_0100": "地面层构筑物与表面", "MAT_0200": "地上层构筑物与表面",
    "MAT_0300": "地下层构筑物与表面", "MAT_0400": "物料供应与分配系统",
    "MAT_0500": "电机与能量传输存储系统", "MAT_0600": "非动力手工具",
    "MAT_0700": "手持机械工具", "MAT_0800": "未指明动力源手工具",
    "MAT_0900": "便携或移动机器设备", "MAT_1000": "固定机器设备",
    "MAT_1100": "输送运输与存储系统", "MAT_1200": "陆地车辆",
    "MAT_1300": "其他运输工具", "MAT_1400": "物料、机器部件、碎片与粉尘",
    "MAT_1500": "化学、爆炸与生物物质", "MAT_1600": "安全装置与防护装备",
    "MAT_1700": "办公、个人与运动装备", "MAT_1800": "生物体与人",
    "MAT_1900": "大宗废弃物", "MAT_2000": "物理现象与自然要素",
    "MAT_9900": "其他材料因子",
}

# ------------------------------------------------------------ 解析稿件表2
def parse_table2(text):
    start = text.index("### 表2")
    end = text.index("### 表3")
    block = text[start:end]
    out = {}
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("| MAT_"):
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        m = re.match(r"(MAT_\d{4})\s+(.+)", parts[0])
        assert m, parts[0]
        code, name = m.group(1), m.group(2)
        vals = []
        for cell in parts[1:5]:
            mm = re.match(r"([−\-]?[\d.]+)（([−\-]?[\d.]+)至([−\-]?[\d.]+)）", cell)
            assert mm, cell
            vals.append(tuple(norm_num(x) for x in mm.groups()))
        out[code] = {"name": name, "vals": vals}
    return out


# ------------------------------------------------------------ 解析稿件表3
def parse_table3(text):
    start = text.index("### 表3")
    end = text.index("## 图注")
    block = text[start:end]
    out = {}
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("| MAT_"):
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        m = re.match(r"(MAT_\d{4})\s+(.+)", parts[0])
        code, name = m.group(1), m.group(2)
        medm = re.match(r"([−\-]?[\d.]+)（([−\-]?[\d.]+)至([−\-]?[\d.]+)）", parts[1])
        posneg = re.match(r"(\d+)/(\d+)", parts[2])
        ci = re.match(r"([−\-]?[\d.]+)至([−\-]?[\d.]+)", parts[3])
        posneg14 = re.match(r"(\d+)/(\d+)", parts[7])
        assert medm and posneg and ci and posneg14, line
        out[code] = {
            "name": name,
            "med24": norm_num(medm.group(1)),
            "q1_24": norm_num(medm.group(2)),
            "q3_24": norm_num(medm.group(3)),
            "pos24": int(posneg.group(1)), "neg24": int(posneg.group(2)),
            "ci_lo": norm_num(ci.group(1)), "ci_hi": norm_num(ci.group(2)),
            "p24": norm_num(parts[4]), "q24": norm_num(parts[5]),
            "med14": norm_num(parts[6]),
            "pos14": int(posneg14.group(1)), "neg14": int(posneg14.group(2)),
            "q14": norm_num(parts[8]),
        }
    return out


T2 = parse_table2(md_text)
T3 = parse_table3(md_text)

# ============================================================ 图1 源 CSV
with open(FIG / "Figure1_source.csv", encoding="utf-8-sig") as fh:
    F1 = list(csv.DictReader(fh))
check(len(F1) == 124, "fig1_csv_rows_124", len(F1))
check(set(r["year"] for r in F1) == {"2014", "2024"}, "fig1_years")
for yr in ("2014", "2024"):
    sub = [r for r in F1 if r["year"] == yr]
    check(len({r["geo"] for r in sub}) == 31, f"fig1_{yr}_geos_31")
    present = [r for r in sub if r["state"] != "missing" and r["total"] != ""]
    check(len({r["geo"] for r in present}) == (31 if yr == "2014" else 30),
          f"fig1_{yr}_total_present", len({r["geo"] for r in present}))
    miss = sorted({r["geo"] for r in sub if r["state"] == "missing"})
    check(miss == ([] if yr == "2014" else ["UK"]), f"fig1_{yr}_missing_UK", miss)

with open(S2 / "matagent_panel.csv", encoding="utf-8-sig") as fh:
    PANEL = {(int(r["year"]), r["geo"], r["severity"]): r for r in csv.DictReader(fh)}
for r in F1:
    pr = PANEL[(int(r["year"]), r["geo"], r["severity"])]
    tot = pr["total"].strip()
    check((r["total"] == "" and tot == "") or (tot != "" and int(r["total"]) == int(float(tot))),
          "fig1_total_match", (r, pr["total"]))
    check(int(r["sum21"]) == int(float(pr["sum21"] or 0)), "fig1_sum21_match")
    if pr["completeness"].strip():
        check(abs(float(r["completeness_pct"]) - float(pr["completeness"]) * 100) < 1e-4,
              "fig1_completeness_match")
    else:
        check(r["completeness_pct"] == "", "fig1_completeness_blank")
    check(int(r["valid"]) == int(pr["valid"]), "fig1_valid_match")
    check(int(r["zero_report"]) == int(pr["zero_report"]), "fig1_zero_match")

for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        flow = R["sample_flow"][yr][sev]
        sub = [r for r in F1 if r["year"] == yr and r["severity"] == sev]
        main = sorted(r["geo"] for r in sub if r["in_main_sample"] == "1")
        check(main == sorted(flow["main_countries"]), f"fig1_main_{yr}_{sev}", main)
        zeros = sorted(r["geo"] for r in sub if r["state"] == "zero_report")
        check(zeros == sorted(flow["zero_countries"]), f"fig1_zero_{yr}_{sev}", zeros)
        check(len(main) == flow["n_main"], f"fig1_main_n_{yr}_{sev}")
        valid_comp = [float(r["completeness_pct"]) for r in sub if r["state"] == "valid"]
        check(len(valid_comp) == flow["n_valid"], f"fig1_valid_n_{yr}_{sev}")
        med = float(np.median(valid_comp))
        check(abs(med - flow["completeness_median"] * 100) < 0.01, f"fig1_med_{yr}_{sev}", med)
        check(abs(min(valid_comp) - flow["completeness_min"] * 100) < 0.01, f"fig1_min_{yr}_{sev}")
        check(abs(max(valid_comp) - flow["completeness_max"] * 100) < 0.01, f"fig1_max_{yr}_{sev}")

by1 = {(r["year"], r["geo"], r["severity"]): r for r in F1}
for geo, val in [("FR", 4.69), ("CH", 36.95), ("IT", 78.05), ("LT", 80.40)]:
    got = round(float(by1[("2024", geo, "D_GE4")]["completeness_pct"]), 2)
    check(abs(got - val) < 1e-9, f"fig1_annotation_{geo}", got)
check(by1[("2024", "IE", "FAT")]["state"] == "zero_report", "fig1_IE_FAT_zero_2024")
check(by1[("2014", "DK", "D_GE4")]["state"] == "valid", "fig1_DK_valid_2014")

# ============================================================ 图2 源 CSV
with open(FIG / "Figure2_source.csv", encoding="utf-8-sig") as fh:
    F2 = list(csv.DictReader(fh))
check(len(F2) == 42, "fig2_csv_rows_42", len(F2))
for sev in ("D_GE4", "FAT"):
    sub = [r for r in F2 if r["severity"] == sev]
    check(len(sub) == 21 and set(r["matagent"] for r in sub) == set(MATS), f"fig2_{sev}_21cats")
    njson = R["composition"]["2024"][sev]["main"]["n"]
    check(all(int(r["n"]) == njson for r in sub), f"fig2_{sev}_n")
    ranks = sorted(int(r["median_rank"]) for r in sub)
    check(ranks == list(range(1, 22)), f"fig2_{sev}_ranks")
    # 排序与降序一致（同值按代码升序）
    order_ref = sorted(MATS, key=lambda m: (-float(next(r["median_pct"] for r in sub if r["matagent"] == m)), m))
    got_order = [r["matagent"] for r in sorted(sub, key=lambda r: int(r["median_rank"]))]
    check(got_order == order_ref, f"fig2_{sev}_rank_order", got_order)
    for r in sub:
        m = r["matagent"]
        j = R["composition"]["2024"][sev]["main"]["categories"][m]
        check(r["label_cn"] == LABEL_CN[m], f"fig2_label_{m}")
        check(abs(float(r["median_pct"]) - round(j["median_pp"], 2)) < 1e-9, f"fig2_med_{sev}_{m}")
        check(abs(float(r["q1_pct"]) - round(j["q1_pp"], 2)) < 1e-9, f"fig2_q1_{sev}_{m}")
        check(abs(float(r["q3_pct"]) - round(j["q3_pp"], 2)) < 1e-9, f"fig2_q3_{sev}_{m}")
        # 表2 2024 两列：D_GE4 2024 为 vals[1]，FAT 2024 为 vals[3]
        idx = 1 if sev == "D_GE4" else 3
        tv = T2[m]["vals"][idx]
        check(abs(tv[0] - float(r["median_pct"])) < 1e-9, f"fig2_table2_med_{sev}_{m}", (tv, r["median_pct"]))
        check(abs(tv[1] - float(r["q1_pct"])) < 1e-9, f"fig2_table2_q1_{sev}_{m}")
        check(abs(tv[2] - float(r["q3_pct"])) < 1e-9, f"fig2_table2_q3_{sev}_{m}")
        # 全量 2014 年表2 两列与 JSON 复核
        j14 = R["composition"]["2014"][sev]["main"]["categories"][m]
        idx14 = 0 if sev == "D_GE4" else 2
        tv14 = T2[m]["vals"][idx14]
        for k, key in enumerate(["median_pp", "q1_pp", "q3_pp"]):
            check(abs(tv14[k] - round(j14[key], 2)) < 1e-9, f"fig2_table2_2014_{sev}_{m}_{key}")

# 表2 结构
check(set(T2) == set(MATS), "table2_21_categories")
check(all(T2[m]["name"] == LABEL_CN[m] for m in MATS), "table2_names")
check(len(T3) == 12, "table3_12_rows", len(T3))

# ============================================================ 图3 源 CSV
with open(FIG / "Figure3_source.csv", encoding="utf-8-sig") as fh:
    F3 = list(csv.DictReader(fh))
check(len(F3) == 42, "fig3_csv_rows_42", len(F3))
by3 = {(r["year"], r["matagent"]): r for r in F3}
for yr, exp_n in [("2024", 8), ("2014", 11)]:
    sub = [r for r in F3 if r["year"] == yr]
    check(len(sub) == 21, f"fig3_{yr}_21cats")
    check(all(int(r["n_pairs"]) == exp_n for r in sub), f"fig3_{yr}_n_pairs")
    check(sum(1 for r in sub if r["q_lt_05"] == "1") == (14 if yr == "2024" else 11),
          f"fig3_{yr}_q_lt_05_count", sum(1 for r in sub if r["q_lt_05"] == "1"))
    for r in sub:
        m = r["matagent"]
        j = R["paired_fat_minus_ge4"][yr]["main"]["categories"][m]
        check(r["label_cn"] == LABEL_CN[m], f"fig3_label_{m}")
        check(abs(float(r["median_pp"]) - round(j["median_pp"], 2)) < 1e-9, f"fig3_med_{yr}_{m}")
        check(abs(float(r["q1_pp"]) - round(j["q1_pp"], 2)) < 1e-9, f"fig3_q1_{yr}_{m}")
        check(abs(float(r["q3_pp"]) - round(j["q3_pp"], 2)) < 1e-9, f"fig3_q3_{yr}_{m}")
        check(abs(float(r["boot_ci_low_pp"]) - round(j["boot_ci_low_pp"], 2)) < 1e-9, f"fig3_cilo_{yr}_{m}")
        check(abs(float(r["boot_ci_high_pp"]) - round(j["boot_ci_high_pp"], 2)) < 1e-9, f"fig3_cihi_{yr}_{m}")
        check(int(r["n_positive"]) == j["n_positive"] and int(r["n_negative"]) == j["n_negative"],
              f"fig3_sign_{yr}_{m}")
        check(abs(float(r["wilcoxon_p"]) - round(j["wilcoxon_p"], 6)) < 1e-9, f"fig3_p_{yr}_{m}")
        check(abs(float(r["bh_q_wilcoxon"]) - round(j["bh_q_wilcoxon"], 6)) < 1e-9, f"fig3_q_{yr}_{m}")
        check(int(r["q_lt_05"]) == int(j["bh_q_wilcoxon"] < 0.05), f"fig3_qflag_{yr}_{m}")
        check(int(r["ci_excludes_zero"]) == int(j["boot_ci_low_pp"] > 0 or j["boot_ci_high_pp"] < 0),
              f"fig3_ciflag_{yr}_{m}")

# 表3 逐格
abs_order = sorted(MATS, key=lambda m: (-abs(R["paired_fat_minus_ge4"]["2024"]["main"]["categories"][m]["median_pp"]), m))[:12]
check(set(T3) == set(abs_order), "table3_top12_set", (sorted(T3), abs_order))
for m in T3:
    r24 = by3[("2024", m)]
    r14 = by3[("2014", m)]
    row = T3[m]
    name_expect = "物料碎片与粉尘" if m == "MAT_1400" else LABEL_CN[m]
    check(row["name"] == name_expect, f"table3_name_{m}", row["name"])
    check(abs(row["med24"] - float(r24["median_pp"])) < 1e-9, f"table3_med24_{m}")
    check(abs(row["q1_24"] - float(r24["q1_pp"])) < 1e-9, f"table3_q1_24_{m}")
    check(abs(row["q3_24"] - float(r24["q3_pp"])) < 1e-9, f"table3_q3_24_{m}")
    check(row["pos24"] == int(r24["n_positive"]) and row["neg24"] == int(r24["n_negative"]),
          f"table3_sign24_{m}")
    check(abs(row["ci_lo"] - float(r24["boot_ci_low_pp"])) < 1e-9, f"table3_cilo_{m}")
    check(abs(row["ci_hi"] - float(r24["boot_ci_high_pp"])) < 1e-9, f"table3_cihi_{m}")
    check(abs(row["p24"] - round(float(r24["wilcoxon_p"]), 4)) < 1e-9, f"table3_p24_{m}")
    check(abs(row["q24"] - round(float(r24["bh_q_wilcoxon"]), 4)) < 1e-9, f"table3_q24_{m}")
    check(abs(row["med14"] - float(r14["median_pp"])) < 1e-9, f"table3_med14_{m}")
    check(row["pos14"] == int(r14["n_positive"]) and row["neg14"] == int(r14["n_negative"]),
          f"table3_sign14_{m}")
    check(abs(row["q14"] - round(float(r14["bh_q_wilcoxon"]), 4)) < 1e-9, f"table3_q14_{m}")

# ============================================================ 图S1 源 CSV
with open(FIG / "FigureS1_source.csv", encoding="utf-8-sig") as fh:
    FS = list(csv.DictReader(fh))
check(len(FS) == 50, "figS1_rows_50", len(FS))
A = [r for r in FS if r["panel"] == "A"]
B = [r for r in FS if r["panel"] == "B"]
check(len(A) == 40 and len(B) == 10, "figS1_panel_sizes", (len(A), len(B)))
sc = R["sensitivity"]["completeness_thresholds"]
for r in A:
    j = sc[r["threshold"]][r["severity"]]
    check(int(r["n_countries"]) == j["n"], f"figS1A_n_{r['threshold']}_{r['severity']}")
    check(abs(float(r["median_pct"]) - round(j["medians_pp"][r["matagent"]], 2)) < 1e-9,
          f"figS1A_val_{r['threshold']}_{r['severity']}_{r['matagent']}")
ft = R["sensitivity"]["fat_count_thresholds"]
for r in B:
    j = ft[r["threshold"]]
    check(int(r["n_fat"]) == j["n_fat"] and int(r["n_pairs"]) == j["n_pairs"],
          f"figS1B_n_{r['threshold']}")
    check(abs(float(r["paired_median_pp"]) - round(j["paired_medians_pp"][r["matagent"]], 2)) < 1e-9,
          f"figS1B_val_{r['threshold']}_{r['matagent']}")
# 正文 3.4 节数字串
for s in ["13、12、10、9与9", "配对数11、10、8、7与7", "16.97、17.71、15.98、15.00与15.00",
          "26.44%至28.33%", "23.08%"]:
    check(s in md_text, f"manuscript_text_{s}")

# ============================================================ 图注与元数据
for s in ["Figure1_source.csv", "Figure2_source.csv", "Figure3_source.csv", "补充图S1"]:
    check(s in md_text, f"caption_ref_{s}")
with open(FIG / "figure_sources.json", encoding="utf-8") as fh:
    META = json.load(fh)
check(len(META["figures"]) == 4, "meta_4_figures")
check([f["source_csv"] for f in META["figures"]] ==
      ["Figure1_source.csv", "Figure2_source.csv", "Figure3_source.csv", "FigureS1_source.csv"],
      "meta_source_csvs")
for f in META["figures"]:
    for k in ("file_png", "file_tif", "source_csv"):
        check((FIG / f[k]).exists(), f"meta_file_{f['id']}_{k}")

# ============================================================ 图像规格
IMG_INFO = {}
for stem in ["Figure1_completeness", "Figure2_2024_composition",
             "Figure3_paired_difference", "FigureS1_sensitivity"]:
    png = FIG / (stem + ".png")
    tif = FIG / (stem + ".tif")
    check(png.exists() and tif.exists(), f"img_exists_{stem}")
    check(png.stat().st_size > 100_000 and tif.stat().st_size > 1_000_000, f"img_size_{stem}")
    im_png = Image.open(png)
    im_tif = Image.open(tif)
    check(im_png.size == im_tif.size, f"img_dims_equal_{stem}", (im_png.size, im_tif.size))
    check(abs(im_png.info["dpi"][0] - 600) < 0.1 and abs(im_png.info["dpi"][1] - 600) < 0.1,
          f"img_dpi_png_{stem}", im_png.info.get("dpi"))
    check(abs(im_tif.info["dpi"][0] - 600) < 0.1 and abs(im_tif.info["dpi"][1] - 600) < 0.1,
          f"img_dpi_tif_{stem}", im_tif.info.get("dpi"))
    w, h = im_png.size
    w_cm, h_cm = round(w / 600 * 2.54, 2), round(h / 600 * 2.54, 2)
    check(13.5 <= w_cm <= 16.5, f"img_width_cm_{stem}", w_cm)
    a = np.asarray(im_png.convert("RGB"))
    mask = (a < 245).any(axis=2)
    ys, xs = np.where(mask)
    margins = [int(xs.min()), int(w - 1 - xs.max()), int(ys.min()), int(h - 1 - ys.max())]
    check(min(margins) >= 5, f"img_no_clip_{stem}", margins)
    IMG_INFO[stem] = {"px": [w, h], "cm": [w_cm, h_cm], "dpi": im_png.info["dpi"],
                      "margins_px": margins, "png_bytes": png.stat().st_size,
                      "tif_bytes": tif.stat().st_size}

# ============================================================ 输出
res = {
    "stage": "阶段3-Eurostat接触方式材料因子",
    "manuscript": MD.name,
    "manuscript_sha256": md_sha,
    "checks_total": len(CHECKS),
    "checks_passed": len(CHECKS) - len(FAILS),
    "fails": FAILS,
    "verdict": "PASS" if not FAILS else "FAIL",
    "table2_rows": len(T2),
    "table3_rows": len(T3),
    "figure1_rows": len(F1),
    "figure2_rows": len(F2),
    "figure3_rows": len(F3),
    "figureS1_rows": len(FS),
    "q_lt_05_counts": {
        "2024": sum(1 for r in F3 if r["year"] == "2024" and r["q_lt_05"] == "1"),
        "2014": sum(1 for r in F3 if r["year"] == "2014" and r["q_lt_05"] == "1"),
    },
    "images": IMG_INFO,
}
with open(SC / "verify_figures_zh_v1.json", "w", encoding="utf-8") as fh:
    json.dump(res, fh, ensure_ascii=False, indent=1)
with open(SC / "verify_figures_zh_v1_out.txt", "w", encoding="utf-8") as fh:
    fh.write(f"checks_total={len(CHECKS)} passed={len(CHECKS)-len(FAILS)} fails={len(FAILS)} verdict={res['verdict']}\n")
    for f in FAILS:
        fh.write("FAIL " + json.dumps(f, ensure_ascii=False) + "\n")
    for k, v in IMG_INFO.items():
        fh.write(f"{k} px={v['px']} cm={v['cm']} margins={v['margins_px']} png={v['png_bytes']} tif={v['tif_bytes']}\n")
print(f"checks_total={len(CHECKS)} passed={len(CHECKS)-len(FAILS)} fails={len(FAILS)} verdict={res['verdict']}")
for f in FAILS[:20]:
    print("FAIL", f)
for k, v in IMG_INFO.items():
    print(k, v["px"], v["cm"], v["margins_px"], v["png_bytes"], v["tif_bytes"])
