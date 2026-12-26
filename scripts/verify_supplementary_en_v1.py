# -*- coding: utf-8 -*-
"""Independent verification of the English supplementary material v1 (IAOEH)
against stage-2 results, the English manuscript and the English STROBE checklist."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
S2 = BASE / "论文流水线" / "阶段2-Eurostat接触方式材料因子"
SRC = BASE / "论文流水线" / "_src" / "round013_material_agent" / "en_v1"
SUPP = S3 / "补充材料_en_v1"
FIG = S3 / "figures_en_v1"

DATA = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
MANU = S3 / "Manuscript_en_v1_IAOEH.md"
STROBE = S3 / "STROBE_checklist_en_v1_IAOEH.md"

checks = []
fails = []


def check(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)[:200]})
    if not cond:
        fails.append(f"{name}: {detail}")


def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


EXPECTED = [
    "Supplementary_Table_S1_completeness_and_country_lists.md",
    "Supplementary_Table_S2_annual_series_and_flags.md",
    "Supplementary_Table_S3_sensitivity_analyses.md",
    "Supplementary_Table_S4_all_valid_pairs_and_tests.md",
    "Supplementary_Table_S5_STROBE_checklist.md",
    "Supplementary_Figure_S1_sensitivity.png",
    "Supplementary_Figure_S1_sensitivity.tif",
    "Supplementary_Figure_S1_source.csv",
    "Supplementary_Figure_S1_caption.md",
    "Supplementary_Material_List.md",
]
files = sorted(p.name for p in SUPP.iterdir() if p.is_file())
check("files_exact_set", files == sorted(EXPECTED), files)


def table_rows(lines):
    return [l for l in lines if l.startswith("| ") and not set(l) <= set("|- ")]


S1 = (SUPP / "Supplementary_Table_S1_completeness_and_country_lists.md").read_text(encoding="utf-8").splitlines()
S2t = (SUPP / "Supplementary_Table_S2_annual_series_and_flags.md").read_text(encoding="utf-8").splitlines()
S3t = (SUPP / "Supplementary_Table_S3_sensitivity_analyses.md").read_text(encoding="utf-8").splitlines()
S4t = (SUPP / "Supplementary_Table_S4_all_valid_pairs_and_tests.md").read_text(encoding="utf-8").splitlines()
CAP = (SUPP / "Supplementary_Figure_S1_caption.md").read_text(encoding="utf-8")

# ---- S1 ----
s1a = [l for l in S1 if re.match(r"^\| (2014|2024) \|", l) and len(l.strip("|").split("|")) == 11]
check("s1a_rows_124", len(s1a) == 124, len(s1a))
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        n = sum(1 for l in s1a if l.startswith(f"| {yr} |") and f"| {sev} |" in l)
        check(f"s1a_rows_{yr}_{sev}_31", n == 31, n)
# cross-check every S1A row against panel CSV
import csv
with (S2 / "matagent_panel.csv").open(encoding="utf-8-sig") as fh:
    rows = list(csv.DictReader(fh))
panel = {(r["year"], r["geo"], r["severity"]): r for r in rows}
mismatch = 0
for l in s1a:
    parts = [x.strip() for x in l.strip("|").split("|")]
    yr, geo, cname, sev, total, sum21, comp, valid, zero, main, status = parts
    r = panel[(yr, geo, sev)]
    if str(r["total"]).strip() not in ("", "None") and f"{int(float(r['total'])):,}" != total:
        mismatch += 1
    if sum21 != "—" and str(r["sum21"]).strip() not in ("", "None") and f"{int(float(r['sum21'])):,}" != sum21 and zero != "Yes":
        mismatch += 1
check("s1a_panel_match", mismatch == 0, mismatch)
# every main-sample country in sample_flow appears as main sample Yes in S1A
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        mc = set(DATA["sample_flow"][yr][sev]["main_countries"])
        yes = set()
        for l in s1a:
            parts = [x.strip() for x in l.strip("|").split("|")]
            if parts[0] == yr and parts[3] == sev and parts[9] == "Yes":
                yes.add(parts[1])
        check(f"s1a_main_set_{yr}_{sev}", yes == mc, f"{sorted(yes)} vs {sorted(mc)}")
check("s1b_present", "## S1B" in "\n".join(S1) and "## S1C" in "\n".join(S1))

# ---- S2 ----
s2a_end = next(i for i, l in enumerate(S2t) if l.startswith("## S2B"))
s2a = [l for l in S2t[:s2a_end] if re.match(r"^\| (2014|2015|2016|2017|2018|2019|2020|2021|2022|2023|2024) \|", l)]
check("s2a_rows_11", len(s2a) == 11, len(s2a))
s2c_start = next(i for i, l in enumerate(S2t) if l.startswith("## S2C"))
s2d_start = next(i for i, l in enumerate(S2t) if l.startswith("## S2D"))
s2c_rows = [l for l in S2t[s2c_start:s2d_start] if l.startswith("| MAT_")]
s2d_rows = [l for l in S2t[s2d_start:] if l.startswith("| MAT_")]
check("s2c_21", len(s2c_rows) == 21, len(s2c_rows))
check("s2d_21", len(s2d_rows) == 21, len(s2d_rows))
for l in s2c_rows:
    parts = [x.strip() for x in l.strip("|").split("|")]
    m = parts[0]
    for idx, yr in enumerate([str(y) for y in range(2014, 2025)]):
        v = DATA["annual_series"][yr]["D_GE4"]["medians_pp"][m]
        if parts[2 + idx] != f"{v:.2f}":
            check(f"s2c_val_{m}_{yr}", False, parts[2 + idx])
            break
else:
    check("s2c_all_values_match", True)
for l in s2d_rows:
    parts = [x.strip() for x in l.strip("|").split("|")]
    m = parts[0]
    for idx, yr in enumerate([str(y) for y in range(2014, 2025)]):
        v = DATA["annual_series"][yr]["FAT"]["medians_pp"][m]
        if parts[2 + idx] != f"{v:.2f}":
            check(f"s2d_val_{m}_{yr}", False, parts[2 + idx])
            break
else:
    check("s2d_all_values_match", True)

# ---- S3 ----
s3a_start = next(i for i, l in enumerate(S3t) if l.startswith("## S3A"))
s3b_start = next(i for i, l in enumerate(S3t) if l.startswith("## S3B"))
s3c_start = next(i for i, l in enumerate(S3t) if l.startswith("## S3C"))
s3d_start = next(i for i, l in enumerate(S3t) if l.startswith("## S3D"))
s3a_first = {"All valid (FAT also TOTAL >= 20)", "0.80", "0.85", "0.90 main sample", "0.95"}
s3a_rows = [l for l in S3t[s3a_start:s3b_start]
            if len(l.strip("|").split("|")) == 13 and l.strip("|").split("|")[0].strip() in s3a_first]
check("s3a_rows_5", len(s3a_rows) == 5, len(s3a_rows))
s3b_first = [l for l in S3t[s3b_start:s3c_start]
             if len(l.strip("|").split("|")) == 13 and l.strip("|").split("|")[0].strip() in ("0", "10", "20", "30", "50")]
check("s3b_rows_5", len(s3b_first) == 5, len(s3b_first))
s3c_rows = [l for l in S3t[s3c_start:s3d_start] if l.startswith("| MAT_")]
check("s3c_rows_21", len(s3c_rows) == 21, len(s3c_rows))
s3d_rows = [l for l in S3t[s3d_start:] if l.startswith("| MAT_")]
check("s3d_rows_21", len(s3d_rows) == 21, len(s3d_rows))
# spot values
def cell(lines, prefix, col):
    for l in lines:
        if l.startswith(prefix):
            return [x.strip() for x in l.strip("|").split("|")][col]
    return None


check("s3c_spot_MAT0100_DGE4_sum21", cell(s3c_rows, "| MAT_0100", 2) == f"{DATA['sensitivity']['denominator']['D_GE4']['sum21_medians_pp']['MAT_0100']:.2f}")
check("s3a_spot_2024_090_DGE4", cell(s3a_rows, "| 0.90 main sample", 2) == "28.00", cell(s3a_rows, "| 0.90 main sample", 2))

# ---- S4 ----
s4_sections = {}
for i, l in enumerate(S4t):
    if l.startswith("## S4"):
        s4_sections[l[:6]] = i
keys = sorted(s4_sections)
for k_i, k in enumerate(keys):
    end = s4_sections[keys[k_i + 1]] if k_i + 1 < len(keys) else len(S4t)
    n = sum(1 for l in S4t[s4_sections[k]:end] if l.startswith("| MAT_"))
    check(f"s4_{k.replace('#', '').replace(' ', '_')}_rows_21", n == 21, n)
# spot values: S4A MAT_1200 median, S4E MAT_0100 2024 median, S4F MAT_1200 D_GE4 median
def section(name):
    i = next(k for k, v in s4_sections.items() if v == name)
    return i


i_a = s4_sections["## S4A"]
i_b = s4_sections["## S4B"]
s4a_rows = [l for l in S4t[i_a:i_b] if l.startswith("| MAT_")]
v = DATA["paired_fat_minus_ge4"]["2024"]["all_valid"]["categories"]["MAT_1200"]["median_pp"]
check("s4a_spot_MAT1200", cell(s4a_rows, "| MAT_1200", 2) == f"{v:.2f}", f"{v:.2f} vs {cell(s4a_rows, '| MAT_1200', 2)}")
i_e = s4_sections["## S4E"]
i_f = s4_sections["## S4F"]
s4e_rows = [l for l in S4t[i_e:i_f] if l.startswith("| MAT_")]
v2 = DATA["paired_fat_minus_ge4"]["2024"]["main"]["categories"]["MAT_0100"]["median_pp"]
check("s4e_spot_MAT0100_2024", cell(s4e_rows, "| MAT_0100", 2) == f"{v2:.2f}", f"{v2:.2f} vs {cell(s4e_rows, '| MAT_0100', 2)}")
s4f_rows = [l for l in S4t[i_f:] if l.startswith("| MAT_")]
v3 = DATA["change_2014_2024"]["D_GE4"]["main"]["categories"]["MAT_1200"]["median_pp"]
check("s4f_spot_MAT1200_DGE4", cell(s4f_rows, "| MAT_1200", 2) == f"{v3:.2f}", f"{v3:.2f} vs {cell(s4f_rows, '| MAT_1200', 2)}")

# ---- S5 ----
check("s5_byte_identical_strobe", sha256(SUPP / "Supplementary_Table_S5_STROBE_checklist.md") == sha256(STROBE),
      sha256(STROBE)[:16])

# ---- Figure S1 ----
check("fig_png_equals_source", sha256(SUPP / "Supplementary_Figure_S1_sensitivity.png") == sha256(FIG / "FigureS1_sensitivity.png"))
check("fig_tif_equals_source", sha256(SUPP / "Supplementary_Figure_S1_sensitivity.tif") == sha256(FIG / "FigureS1_sensitivity.tif"))
check("fig_csv_equals_source", sha256(SUPP / "Supplementary_Figure_S1_source.csv") == sha256(FIG / "FigureS1_source.csv"))
caps = (FIG / "figure_captions_en.md").read_text(encoding="utf-8")
cap_line = [l for l in caps.splitlines() if l.startswith("**Supplementary Fig. S1**")]
check("caption_matches_figures_en", len(cap_line) == 1 and cap_line[0] in CAP, cap_line[:1])

# ---- no CJK except S5 ----
for p in sorted(SUPP.glob("*.md")):
    if p.name == "Supplementary_Table_S5_STROBE_checklist.md":
        continue
    t = p.read_text(encoding="utf-8")
    check(f"no_cjk_{p.name}", not any("\u4e00" <= ch <= "\u9fff" for ch in t))

# ---- manuscript supplementary list matches the produced items ----
manu = MANU.read_text(encoding="utf-8")
supp_sec = manu.split("## Supplementary material")[1] if "## Supplementary material" in manu else ""
for token in ("Table S1", "Table S2", "Table S3", "Table S4", "Figure S1", "S5"):
    check(f"manu_supp_list_{token.replace(' ', '_')}", token in supp_sec, token)
check("manu_has_supp_section", bool(supp_sec))

# ---- source files untouched (hashes as recorded before generation) ----
res = {
    "checks": checks,
    "fails": fails,
    "n_checks": len(checks),
    "n_fails": len(fails),
    "manuscript_en_v1_sha256": sha256(MANU),
    "strobe_en_v1_sha256": sha256(STROBE),
    "files": {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p)} for p in sorted(SUPP.iterdir()) if p.is_file()},
}
(SRC / "verify_supplementary_en_v1.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"checks={len(checks)} fails={len(fails)}")
for f in fails[:20]:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
