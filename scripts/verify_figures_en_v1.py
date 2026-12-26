# -*- coding: utf-8 -*-
"""Independent verification of the English figure set (figures_en_v1) for Manuscript_en_v1_IAOEH.md.

Checks:
  A. 8 image files exist, RGB, 600 dpi, PNG and TIFF same pixel size, non-white content bbox inside margins.
  B. The 4 English source CSVs reproduce the Chinese source CSVs numerically (all columns except label).
  C. All 21 English category labels used in the figures appear verbatim in Manuscript_en_v1_IAOEH.md Table 2.
  D. Figure captions Fig. 1-3 in figure_captions_en.md match the manuscript "Figure legends" section verbatim.
  E. Key plotted values equal the manuscript text / Table 1-3 (spot checks across all four figures).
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
S3 = BASE / "阶段3-Eurostat接触方式材料因子"
ZH = S3 / "figures"
EN = S3 / "figures_en_v1"
MS = S3 / "Manuscript_en_v1_IAOEH.md"
OUT = Path(__file__).with_name("verify_figures_en_v1.json")

checks = []


def ck(cond, msg):
    checks.append({"ok": bool(cond), "msg": msg})
    if not cond:
        print("FAIL:", msg)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_csv(p):
    with open(p, encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


ms = MS.read_text(encoding="utf-8")
ms_norm = re.sub(r"\s+", " ", ms)

# ---------------------------------------------------------------- A. image files
stems = ["Figure1_completeness", "Figure2_2024_composition",
         "Figure3_paired_difference", "FigureS1_sensitivity"]
img_info = []
for stem in stems:
    png = EN / (stem + ".png")
    tif = EN / (stem + ".tif")
    ck(png.exists() and tif.exists(), f"{stem}: PNG and TIFF exist")
    im_p, im_t = Image.open(png), Image.open(tif)
    ck(im_p.mode == "RGB", f"{stem}.png mode RGB (got {im_p.mode})")
    ck(im_t.mode == "RGB", f"{stem}.tif mode RGB (got {im_t.mode})")
    ck(im_p.size == im_t.size, f"{stem}: PNG/TIFF same size {im_p.size}")
    dp, dt = im_p.info.get("dpi", (0, 0)), im_t.info.get("dpi", (0, 0))
    ck(abs(dp[0] - 600) < 0.6 and abs(dp[1] - 600) < 0.6, f"{stem}.png 600 dpi (got {dp})")
    ck(abs(dt[0] - 600) < 0.6 and abs(dt[1] - 600) < 0.6, f"{stem}.tif 600 dpi (got {dt})")
    ck(im_t.info.get("compression") == "tiff_lzw", f"{stem}.tif LZW compression (got {im_t.info.get('compression')})")
    ck(im_p.size[0] >= 3000 and im_p.size[1] >= 1500, f"{stem}: sufficient pixels {im_p.size}")
    # non-white content bounding box stays inside a small margin (no clipping at edges)
    arr = np.asarray(im_p.convert("L"))
    mask = arr < 250
    ys, xs = np.where(mask)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())
    w, h = im_p.size
    ck(x0 >= 5 and y0 >= 5 and x1 <= w - 6 and y1 <= h - 6,
       f"{stem}: non-white bbox {x0},{y0}-{x1},{y1} inside {w}x{h} with margin")
    img_info.append({"stem": stem, "size": list(im_p.size), "dpi": list(dp[:2]),
                     "png_sha256": sha256(png), "tif_sha256": sha256(tif),
                     "png_bytes": png.stat().st_size, "tif_bytes": tif.stat().st_size,
                     "bbox": [x0, y0, x1, y1]})

# ---------------------------------------------------------------- B. source CSV numeric identity
pairs = [("Figure1_source.csv", set()), ("Figure2_source.csv", {"label_cn", "label_en"}),
         ("Figure3_source.csv", {"label_cn", "label_en"}), ("FigureS1_source.csv", {"label_cn", "label_en"})]
for name, drop in pairs:
    zh = read_csv(ZH / name)
    en = read_csv(EN / name)
    ck(len(zh) == len(en), f"{name}: row count {len(zh)} == {len(en)}")
    for i, (rz, re_) in enumerate(zip(zh, en)):
        for k in rz:
            if k in drop:
                continue
            ck(rz[k] == re_.get(k), f"{name} row {i} col {k}: {rz[k]!r} == {re_.get(k)!r}")
        if "label_en" in re_:
            ck(re_["label_en"] in ms_norm, f"{name} row {i} label_en present verbatim in manuscript: {re_['label_en']}")
    ck(all(re_["label_en"] in ms_norm for re_ in en if "label_en" in re_), f"{name}: every label_en appears in manuscript")

# ---------------------------------------------------------------- C. captions match manuscript legends
caps = (EN / "figure_captions_en.md").read_text(encoding="utf-8")
cap_norm = re.sub(r"\s+", " ", caps)
for legend in [
    "**Fig. 1** Decomposition completeness by country, 2014 and 2024 (D_GE4 and FAT). Horizontal line: 0.90 threshold. Zero-reporting countries are marked 0. Source data: Figure1_source.csv.",
    "**Fig. 2** Median shares of the 21 material-agent categories in the 2024 main samples: Panel A, D_GE4 (n = 13), Panel B, FAT (n = 10). Source data: Figure2_source.csv.",
    "**Fig. 3** Within-country-year paired difference between fatal and non-fatal shares, 2024 main pairs (n = 8) and 2014 main pairs (n = 11). Points and intervals are medians and bootstrap 95% intervals. Source data: Figure3_source.csv.",
]:
    ck(legend in cap_norm, f"caption present in figure_captions_en.md: {legend[:40]}...")
    ck(legend in ms_norm, f"caption matches manuscript Figure legends: {legend[:40]}...")

# ---------------------------------------------------------------- D. spot checks against manuscript text
checks_list = [
    "28.00%", "17.80%", "8.42%", "8.38%", "6.55%", "23.08%", "15.25%", "9.37%",
    "15.98", "12.06", "23.78", "0.0363", "−12.17", "−8.32", "4.29", "21.63",
    "4.69%", "36.95%", "78.05%", "80.40%", "16.97", "17.71", "15.00",
]
for v in checks_list:
    ck(v in ms, f"key value present in manuscript: {v}")

# source-key consistency (re-read English CSVs, assert values drawn in script)
f2 = read_csv(EN / "Figure2_source.csv")
k2 = {(r["severity"], r["matagent"]): r for r in f2}
ck(abs(float(k2[("D_GE4", "MAT_0100")]["median_pct"]) - 28.0) < 1e-9, "Fig2 2024 D_GE4 MAT_0100 median 28.00")
ck(abs(float(k2[("FAT", "MAT_1200")]["median_pct"]) - 23.08) < 1e-9, "Fig2 2024 FAT MAT_1200 median 23.08")
f3 = read_csv(EN / "Figure3_source.csv")
k3 = {(r["year"], r["matagent"]): r for r in f3}
ck(abs(float(k3[("2024", "MAT_1200")]["median_pp"]) - 15.98) < 1e-9, "Fig3 2024 MAT_1200 median 15.98")
ck(float(k3[("2024", "MAT_1200")]["bh_q_wilcoxon"]) < 0.05, "Fig3 2024 MAT_1200 BH q < 0.05 (filled)")
ck(abs(float(k3[("2014", "MAT_1200")]["median_pp"]) - 21.63) < 1e-9, "Fig3 2014 MAT_1200 median 21.63")
fs1 = read_csv(EN / "FigureS1_source.csv")
a = {(r["threshold"], r["severity"], r["matagent"]): r for r in fs1 if r["panel"] == "A"}
b = {(r["threshold"], r["matagent"]): r for r in fs1 if r["panel"] == "B"}
ck(abs(float(a[("0.8", "D_GE4", "MAT_0100")]["median_pct"]) - 28.33) < 1e-9, "FigS1 A 0.80 D_GE4 MAT_0100 28.33")
ck(abs(float(b[("0", "MAT_1200")]["paired_median_pp"]) - 16.97) < 1e-9, "FigS1 B 0 MAT_1200 16.97")
ck(b[("0", "MAT_1200")]["n_pairs"] == "11" and b[("50", "MAT_1200")]["n_pairs"] == "7", "FigS1 B pairs 11 -> 7")
labels_unique = sorted({r["label_en"] for r in f2})
ck(len(labels_unique) == 21, f"21 distinct English category labels (got {len(labels_unique)})")
ck(len({m for m in [r["matagent"] for r in f2]}) == 21, "21 distinct material-agent codes in Figure2_source")

# ---------------------------------------------------------------- summary
passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
summary = {
    "script": "_src/round013_material_agent/en_v1/verify_figures_en_v1.py",
    "stamp": "2026-12-27",
    "checks_total": len(checks),
    "checks_passed": passed,
    "checks_failed": failed,
    "verdict": "PASS" if failed == 0 else "FAIL",
    "images": img_info,
    "manuscript_sha256": sha256(MS),
    "failed_items": [c["msg"] for c in checks if not c["ok"]],
}
OUT.write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print("checks:", len(checks), "passed:", passed, "failed:", failed, "verdict:", summary["verdict"])
for it in img_info:
    print(it["stem"], it["size"], it["dpi"], it["png_bytes"], it["tif_bytes"])
sys.exit(0 if failed == 0 else 1)
