# -*- coding: utf-8 -*-
"""Generate round-013 candidate 2 English supplementary material v1 for IAOEH
(Tables S1-S4, S5 STROBE copy, Supplementary Figure S1 archive and caption,
manifest) from the same stage-2 data as the Chinese v1 supplementary files,
and assert every row/count against results_stage2.json and matagent_panel.csv."""
import csv
import hashlib
import json
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
S2 = BASE / "论文流水线" / "阶段2-Eurostat接触方式材料因子"
SRC = BASE / "论文流水线" / "_src" / "round013_material_agent" / "en_v1"
SUPP = S3 / "补充材料_en_v1"
SUPP.mkdir(parents=True, exist_ok=True)

DATA = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
STROBE = S3 / "STROBE_checklist_en_v1_IAOEH.md"
MANU = S3 / "Manuscript_en_v1_IAOEH.md"
FIG = S3 / "figures_en_v1"

checks = []
fails = []


def check(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)[:300]})
    if not cond:
        fails.append(f"{name}: {detail}")


EN = {
    "AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CH": "Switzerland",
    "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark",
    "EE": "Estonia", "EL": "Greece", "ES": "Spain", "FI": "Finland",
    "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland",
    "IS": "Iceland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
    "LV": "Latvia", "MT": "Malta", "NL": "Netherlands", "NO": "Norway",
    "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden",
    "SI": "Slovenia", "SK": "Slovakia", "UK": "United Kingdom",
}
GEOS = list(EN.keys())
MATS = [
    "MAT_0100", "MAT_0200", "MAT_0300", "MAT_0400", "MAT_0500", "MAT_0600", "MAT_0700",
    "MAT_0800", "MAT_0900", "MAT_1000", "MAT_1100", "MAT_1200", "MAT_1300", "MAT_1400",
    "MAT_1500", "MAT_1600", "MAT_1700", "MAT_1800", "MAT_1900", "MAT_2000", "MAT_9900",
]
LABEL = {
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
YEARS = [str(y) for y in range(2014, 2025)]

# every English label must appear verbatim in the English manuscript Table 2
manu_text = MANU.read_text(encoding="utf-8")
for m in MATS:
    check(f"label_in_manuscript_{m}", LABEL[m] in manu_text, LABEL[m])

# read panel
with (S2 / "matagent_panel.csv").open(encoding="utf-8-sig") as fh:
    rows = list(csv.DictReader(fh))
for r in rows:
    for k in ["total", "sum21", "completeness", "valid", "zero_report", "n_flag_cells",
              "n_missing_mat"] + MATS:
        if r.get(k, "") != "":
            r[k] = float(r[k])
        else:
            r[k] = None
panel = {(r["year"], r["geo"], r["severity"]): r for r in rows}
check("panel_rows_682", len(rows) == 682, len(rows))
check("panel_keys_31", sorted({r["geo"] for r in rows}) == sorted(GEOS), len({r["geo"] for r in rows}))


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
lines.append("# Supplementary Table S1 Country-level completeness and threshold country lists, 2014 and 2024")
lines.append("")
lines.append("> Data source: stage 2 `matagent_panel.csv` (682 rows) and `results_stage2.json` (`sample_flow`, `paired_fat_minus_ge4`, `change_2014_2024`). Completeness equals sum21 divided by the official TOTAL. Status values: Main sample; Valid, completeness below 0.90; Completeness met but FAT total below 20; Zero-reporting; Missing in the source table. Zero-reporting means TOTAL is greater than 0 while all 21 MAT categories are 0 and is not treated as a zero share. In 2014 and 2024 none of the 31 countries had a status flag for either severity.")
lines.append("")
lines.append("## S1A Country-level completeness, 2014 and 2024 (31 countries x 2 years x 2 severities)")
lines.append("")
lines.append("| Year | Country code | Country | Severity | TOTAL | sum21 | Completeness (%) | Valid | Zero-reporting | Main sample | Status |")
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
                flag_valid = "No"
                flag_zero = "—"
                in_main = "No"
                status = "Missing in the source table"
                check(f"s1_miss_panel_{yr}_{sev}_{geo}", r["total"] is None and r["valid"] == 0)
            elif geo in zero_set:
                total = f"{int(r['total']):,}"
                sum21 = "0"
                comp = "0.00"
                flag_valid = "No"
                flag_zero = "Yes"
                in_main = "No"
                status = "Zero-reporting"
                check(f"s1_zero_panel_{yr}_{sev}_{geo}", r["total"] > 0 and r["sum21"] == 0 and r["zero_report"] == 1)
            else:
                total = f"{int(r['total']):,}"
                sum21 = f"{int(r['sum21']):,}"
                comp = c_pct(r["completeness"])
                flag_valid = "Yes"
                flag_zero = "No"
                in_main = "Yes" if geo in main_set else "No"
                if geo in main_set:
                    status = "Main sample"
                elif sev == "FAT" and r["completeness"] >= 0.90:
                    status = "Completeness met but FAT total below 20"
                else:
                    status = "Valid, completeness below 0.90"
                check(f"s1_valid_panel_{yr}_{sev}_{geo}", r["valid"] == 1 and r["zero_report"] == 0)
                check(f"s1_comp_ge_{yr}_{sev}_{geo}", r["completeness"] >= 0.90 if geo in main_set else True)
            lines.append(f"| {yr} | {geo} | {EN[geo]} | {sev} | {total} | {sum21} | {comp} | {flag_valid} | {flag_zero} | {in_main} | {status} |")

check("s1_rows_124", sum(1 for x in lines if x.startswith("| 20")) == 124, sum(1 for x in lines if x.startswith("| 20")))

lines.append("")
lines.append("## S1B Completeness threshold country lists by year and severity")
lines.append("")
lines.append("| Year | Severity | Threshold | Countries | Country list |")
lines.append("|---|---|---|---|---|")
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        sf = DATA["sample_flow"][yr][sev]
        for thr in ("0.8", "0.85", "0.9", "0.95"):
            cs = sf["threshold_countries"][thr]
            check(f"s1_thr_cnt_{yr}_{sev}_{thr}", sf["threshold_counts"][thr] == len(cs))
            lines.append(f"| {yr} | {sev} | {thr} | {len(cs)} | {', '.join(cs)} |")
        mc = sf["main_countries"]
        thr_label = "Main sample (completeness at least 0.90, no flag" + (", FAT also TOTAL at least 20" if sev == "FAT" else "") + ")"
        lines.append(f"| {yr} | {sev} | {thr_label} | {len(mc)} | {', '.join(mc)} |")

lines.append("")
lines.append("## S1C Main-sample, zero-reporting, missing and paired-sample country lists")
lines.append("")
lines.append("| Group | Year | Countries | Country list |")
lines.append("|---|---|---|---|")
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        sf = DATA["sample_flow"][yr][sev]
        lines.append(f"| Main sample {sev} | {yr} | {len(sf['main_countries'])} | {', '.join(sf['main_countries'])} |")
        lines.append(f"| Zero-reporting {sev} | {yr} | {len(sf['zero_countries'])} | {', '.join(sf['zero_countries'])} |")
        lines.append(f"| Missing in source table {sev} | {yr} | {len(sf['missing_countries'])} | {', '.join(sf['missing_countries']) if sf['missing_countries'] else 'None'} |")
for yr in ("2014", "2024"):
    q = DATA["paired_fat_minus_ge4"][yr]
    for k, nm in (("main", "Within-country-year FAT minus D_GE4 main pairs"),
                  ("all_valid", "Within-country-year FAT minus D_GE4 all-valid pairs")):
        cs = q[k]["countries"]
        check(f"s1_pair_n_{yr}_{k}", q[k]["n_pairs"] == len(cs))
        lines.append(f"| {nm} | {yr} | {len(cs)} | {', '.join(cs)} |")
for sev in ("D_GE4", "FAT"):
    ch = DATA["change_2014_2024"][sev]
    for k, nm in (("main", "Cross-year paired change, main sample"),
                  ("all_valid", "Cross-year paired change, all valid")):
        cs = ch[k]["countries"]
        check(f"s1_change_n_{sev}_{k}", ch[k]["n_pairs"] == len(cs))
        lines.append(f"| {nm} {sev} | 2014 to 2024 | {len(cs)} | {', '.join(cs)} |")

s1_path = SUPP / "Supplementary_Table_S1_completeness_and_country_lists.md"
s1_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

# ---------------- S2 ----------------
L = []
L.append("# Supplementary Table S2 Annual descriptive series and status flags, 2014 to 2024")
L.append("")
L.append("> Data source: stage 2 `results_stage2.json` (`annual_series`, `flags`). Annual samples required completeness of at least 0.90 and no flag, and for FAT a TOTAL of at least 20 accidents. The set of countries changes by year and 2020 had a large b-flag break (29 countries), so values across years are descriptive only and are not interpreted as a trend.")
L.append("")
L.append("## S2A Annual sample sizes and flags within the main sample")
L.append("")
L.append("| Year | D_GE4 main countries | D_GE4 flagged in main | D_GE4 flagged countries | FAT main countries | FAT flagged in main | FAT flagged countries | Flagged cells in full table | Flag types in full table | Flagged countries in full table |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
for yr in YEARS:
    a = DATA["annual_series"][yr]
    fl = DATA["flags"][yr]
    dgf = ", ".join(a["D_GE4"]["flagged_countries"]) or "None"
    fatf = ", ".join(a["FAT"]["flagged_countries"]) or "None"
    types = ", ".join(f"{k}={v}" for k, v in fl["by_type"].items()) or "None"
    L.append(f"| {yr} | {a['D_GE4']['n']} | {a['D_GE4']['n_flagged']} | {dgf} | {a['FAT']['n']} | {a['FAT']['n_flagged']} | {fatf} | {fl['total']} | {types} | {fl['n_geos']} |")
    check(f"s2_nflag_le_n_{yr}", a["D_GE4"]["n_flagged"] <= a["D_GE4"]["n"] and a["FAT"]["n_flagged"] <= a["FAT"]["n"])

L.append("")
L.append("## S2B Annual flag summary (full table)")
L.append("")
L.append("| Year | Flagged cells | Flag types | Flagged countries |")
L.append("|---|---|---|---|")
for yr in YEARS:
    fl = DATA["flags"][yr]
    types = ", ".join(f"{k}={v}" for k, v in fl["by_type"].items()) or "None"
    L.append(f"| {yr} | {fl['total']} | {types} | {fl['n_geos']} |")
tot_flags = sum(DATA["flags"][yr]["total"] for yr in YEARS)
check("s2_flags_sum_1562", tot_flags == 1562, tot_flags)
L.append("")
L.append("Total: 2014 to 2024 flagged cells in the full table, 1,562 cells, all of type b, in 2017, 2019, 2020, 2022 and 2023.")

for sev in ("D_GE4", "FAT"):
    L.append("")
    L.append(f"## S2{'C' if sev == 'D_GE4' else 'D'} Annual main-sample median shares of the 21 categories ({sev}, %)")
    L.append("")
    L.append("| Material agent | Category | " + " | ".join(YEARS) + " |")
    L.append("|---|---|" + "---|" * len(YEARS))
    for m in MATS:
        vals = []
        for yr in YEARS:
            v = DATA["annual_series"][yr][sev]["medians_pp"].get(m)
            check(f"s2_val_{sev}_{yr}_{m}", v is not None, v)
            vals.append(f2(v) if v is not None else "—")
        L.append(f"| {m} | {LABEL[m]} | " + " | ".join(vals) + " |")

s2_path = SUPP / "Supplementary_Table_S2_annual_series_and_flags.md"
s2_path.write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------------- S3 ----------------
L = []
L.append("# Supplementary Table S3 Sensitivity to completeness threshold, FAT count threshold, denominator and EU27 aggregate")
L.append("")
L.append("> Data source: stage 2 `results_stage2.json` (`sensitivity`). Completeness-threshold and FAT-count-threshold sensitivity concern 2024. The denominator comparison uses the 2024 main sample. EU27_2020 is the Eurostat official aggregate code, a population-weighted aggregation of reporting countries with completeness of only 35% to 56%, retained as an incomplete reference only.")
L.append("")
L.append("## S3A Completeness threshold sensitivity, 2024")
L.append("")
L.append("| Threshold | D_GE4 countries | D_GE4 MAT_0100 | D_GE4 MAT_1400 | D_GE4 MAT_1100 | D_GE4 MAT_0200 | D_GE4 MAT_0600 | FAT countries | FAT MAT_1200 | FAT MAT_0100 | FAT MAT_1400 | FAT MAT_0900 | FAT MAT_1800 |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
order_thr = ["all_valid", "0.8", "0.85", "0.9", "0.95"]
nm_thr = {"all_valid": "All valid (FAT also TOTAL >= 20)", "0.8": "0.80", "0.85": "0.85", "0.9": "0.90 main sample", "0.95": "0.95"}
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
L.append("Country lists under completeness thresholds, 2024:")
L.append("")
L.append("| Threshold | Severity | Countries | Country list |")
L.append("|---|---|---|---|")
for thr in order_thr:
    for sev in ("D_GE4", "FAT"):
        x = DATA["sensitivity"]["completeness_thresholds"][thr][sev]
        L.append(f"| {nm_thr[thr]} | {sev} | {x['n']} | {', '.join(x['countries'])} |")

L.append("")
L.append("## S3B FAT count threshold sensitivity, 2024")
L.append("")
L.append("| FAT count threshold | FAT countries | Pairs | FAT MAT_1200 | FAT MAT_0100 | FAT MAT_1400 | FAT MAT_0900 | FAT MAT_1800 | Paired MAT_1200 | Paired MAT_1400 | Paired MAT_0100 | Paired MAT_0900 | Paired MAT_0600 |")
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
L.append("Country and pair lists under FAT count thresholds:")
L.append("")
L.append("| FAT count threshold | FAT country list | Pair list |")
L.append("|---|---|---|")
for thr in ("0", "10", "20", "30", "50"):
    x = DATA["sensitivity"]["fat_count_thresholds"][thr]
    pairs = ["-".join(p) if isinstance(p, list) else str(p) for p in x["pairs"]]
    L.append(f"| {thr} | {', '.join(x['fat_countries'])} | {', '.join(pairs)} |")

L.append("")
L.append("## S3C Denominator sensitivity, 2024 (sum21 versus official TOTAL)")
L.append("")
den = DATA["sensitivity"]["denominator"]
L.append(f"2024 main-sample D_GE4 n={den['D_GE4']['n']}, median sample completeness {c_pct(den['D_GE4']['completeness_of_sample_median'])}%. FAT n={den['FAT']['n']}, median sample completeness {c_pct(den['FAT']['completeness_of_sample_median'])}%. The difference is the sum21-denominator value minus the TOTAL-denominator value, in percentage points.")
max_diff = 0.0
L.append("")
L.append("| Material agent | Category | D_GE4 sum21 denominator (%) | D_GE4 TOTAL denominator (%) | D_GE4 difference (pp) | FAT sum21 denominator (%) | FAT TOTAL denominator (%) | FAT difference (pp) |")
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
L.append("## S3D EU27_2020 official aggregate reference")
L.append("")
L.append("| Year | Severity | TOTAL | sum21 | Completeness (%) | Flags |")
L.append("|---|---|---|---|---|---|")
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        e = DATA["sensitivity"]["eu27_reference"][yr][sev]
        fl = ", ".join(f"{k}={v}" for k, v in e["flags"].items()) or "None"
        L.append(f"| {yr} | {sev} | {int(e['total']):,} | {int(e['sum21']):,} | {c_pct(e['completeness'])} | {fl} |")
L.append("")
L.append("| Material agent | Category | 2014 D_GE4 (%) | 2014 FAT (%) | 2024 D_GE4 (%) | 2024 FAT (%) |")
L.append("|---|---|---|---|---|---|")
for m in MATS:
    vals = [DATA["sensitivity"]["eu27_reference"][yr][sev]["shares_pp"][m] for yr in ("2014", "2024") for sev in ("D_GE4", "FAT")]
    L.append(f"| {m} | {LABEL[m]} | {f2(vals[0])} | {f2(vals[1])} | {f2(vals[2])} | {f2(vals[3])} |")

s3_path = SUPP / "Supplementary_Table_S3_sensitivity_analyses.md"
s3_path.write_text("\n".join(L) + "\n", encoding="utf-8")


# ---------------- S4 ----------------
def paired_block(L, block, title, desc):
    L.append("")
    L.append(f"## {title}")
    L.append("")
    L.append(desc)
    L.append("")
    L.append("| Material agent | Category | Median difference (pp) | IQR (pp) | Positive/Negative/Zero | Bootstrap 95% interval (pp) | Wilcoxon p | Sign test p | Permutation mean p | BH q |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    cats = block["categories"]
    check(f"s4_{title}_ncats", len(cats) == 21, len(cats))
    for m in MATS:
        c = cats[m]
        pos = f"{c['n_positive']}/{c['n_negative']}/{c['n_zero']}"
        L.append(f"| {m} | {LABEL[m]} | {f2(c['median_pp'])} | {f2(c['q1_pp'])} to {f2(c['q3_pp'])} | {pos} | {f2(c['boot_ci_low_pp'])} to {f2(c['boot_ci_high_pp'])} | {fp(c['wilcoxon_p'])} | {fp(c['sign_test_p'])} | {fp(c['perm_mean_p'])} | {fp(c['bh_q_wilcoxon'])} |")


def change_block(L, block, title, desc):
    L.append("")
    L.append(f"## {title}")
    L.append("")
    L.append(desc)
    L.append("")
    L.append("| Material agent | Category | Median change (pp) | IQR (pp) | Up/Down/Zero | Bootstrap 95% interval (pp) | Wilcoxon p | Sign test p | Permutation mean p | BH q |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    cats = block["categories"]
    check(f"s4_{title}_ncats", len(cats) == 21, len(cats))
    for m in MATS:
        c = cats[m]
        pos = f"{c['n_up']}/{c['n_down']}/{c['n_zero']}"
        L.append(f"| {m} | {LABEL[m]} | {f2(c['median_pp'])} | {f2(c['q1_pp'])} to {f2(c['q3_pp'])} | {pos} | {f2(c['boot_ci_low_pp'])} to {f2(c['boot_ci_high_pp'])} | {fp(c['wilcoxon_p'])} | {fp(c['sign_test_p'])} | {fp(c['perm_mean_p'])} | {fp(c['bh_q_wilcoxon'])} |")


L = []
L.append("# Supplementary Table S4 All-valid paired differences and changes with Wilcoxon, sign and permutation tests")
L.append("")
L.append("> Data source: stage 2 `results_stage2.json` (`paired_fat_minus_ge4`, `change_2014_2024`). The paired difference is the within-country-year FAT share minus the D_GE4 share, with positive values indicating a higher fatal share. Bootstrap intervals use 2,000 country resamples (seed 20261226), p is the two-sided Wilcoxon test, the sign test is an exact binomial test, the permutation test uses 20,000 sign-flip draws of the mean, and BH q is the Benjamini-Hochberg correction across the 21 categories based on the Wilcoxon p.")
L.append("")
for yr, tag in (("2024", "S4A"), ("2014", "S4B")):
    blk = DATA["paired_fat_minus_ge4"][yr]["all_valid"]
    ctry = blk["countries"]
    paired_block(
        L, blk, f"{tag} All-valid within-country-year pairs in {yr} (FAT minus D_GE4, n={blk['n_pairs']} pairs)",
        f"In {yr} there were {blk['n_pairs']} all-valid pairs: {', '.join(ctry)}. All valid means both severities were valid with completeness at least 0.90 and no flag, without a FAT count threshold.",
    )
for sev, tag in (("D_GE4", "S4C"), ("FAT", "S4D")):
    blk = DATA["change_2014_2024"][sev]["all_valid"]
    ctry = blk["countries"]
    change_block(
        L, blk, f"{tag} All-valid within-country change from 2014 to 2024 for {sev} (n={blk['n_pairs']} pairs)",
        f"There were {blk['n_pairs']} all-valid cross-year pairs for {sev}: {', '.join(ctry)}. The change is the 2024 country share minus the 2014 country share in percentage points and is a secondary exploratory analysis.",
    )

# S4E main pairs sign and permutation tests
L.append("")
L.append("## S4E Sign and permutation tests in the main paired samples (2024 n=8 pairs, 2014 n=11 pairs)")
L.append("")
L.append("| Material agent | Category | 2024 median difference (pp) | 2024 sign test p | 2024 permutation mean p | 2024 BH q | 2014 median difference (pp) | 2014 sign test p | 2014 permutation mean p | 2014 BH q |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
for m in MATS:
    a = DATA["paired_fat_minus_ge4"]["2024"]["main"]["categories"][m]
    b = DATA["paired_fat_minus_ge4"]["2014"]["main"]["categories"][m]
    L.append(f"| {m} | {LABEL[m]} | {f2(a['median_pp'])} | {fp(a['sign_test_p'])} | {fp(a['perm_mean_p'])} | {fp(a['bh_q_wilcoxon'])} | {f2(b['median_pp'])} | {fp(b['sign_test_p'])} | {fp(b['perm_mean_p'])} | {fp(b['bh_q_wilcoxon'])} |")

# S4F main-sample cross-year change tests
L.append("")
L.append("## S4F Cross-year change tests in the main samples, 2014 to 2024 (D_GE4 n=13 pairs, FAT n=9 pairs)")
L.append("")
L.append("| Material agent | Category | D_GE4 median change (pp) | D_GE4 sign test p | D_GE4 permutation mean p | D_GE4 BH q | FAT median change (pp) | FAT sign test p | FAT permutation mean p | FAT BH q |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
for m in MATS:
    a = DATA["change_2014_2024"]["D_GE4"]["main"]["categories"][m]
    b = DATA["change_2014_2024"]["FAT"]["main"]["categories"][m]
    L.append(f"| {m} | {LABEL[m]} | {f2(a['median_pp'])} | {fp(a['sign_test_p'])} | {fp(a['perm_mean_p'])} | {fp(a['bh_q_wilcoxon'])} | {f2(b['median_pp'])} | {fp(b['sign_test_p'])} | {fp(b['perm_mean_p'])} | {fp(b['bh_q_wilcoxon'])} |")

s4_path = SUPP / "Supplementary_Table_S4_all_valid_pairs_and_tests.md"
s4_path.write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------------- S5 STROBE copy ----------------
s5_path = SUPP / "Supplementary_Table_S5_STROBE_checklist.md"
shutil.copyfile(STROBE, s5_path)
check("s5_strobe_identical", sha256(STROBE) == sha256(s5_path))

# ---------------- Supplementary Figure S1 ----------------
for src_name, dst_name in (
    ("FigureS1_sensitivity.png", "Supplementary_Figure_S1_sensitivity.png"),
    ("FigureS1_sensitivity.tif", "Supplementary_Figure_S1_sensitivity.tif"),
    ("FigureS1_source.csv", "Supplementary_Figure_S1_source.csv"),
):
    sp = FIG / src_name
    dp = SUPP / dst_name
    shutil.copyfile(sp, dp)
    check(f"supp_fig_copy_{dst_name}", sha256(sp) == sha256(dp))

fig_caption = """# Supplementary Figure S1 caption

**Supplementary Fig. S1** Sensitivity of the 2024 results to the completeness threshold and the fatal-count threshold. A: median share of four key material-agent categories at completeness thresholds 0.80 to 0.95 and in all valid countries (country counts D_GE4/FAT below the axis). B: paired median difference for land vehicles and ground-level buildings and surfaces across FAT count thresholds of 0, 10, 20, 30 and 50 accidents (numbers of pairs and FAT countries below the axis). Source data: FigureS1_source.csv.

Archived source data file in this folder: `Supplementary_Figure_S1_source.csv` (byte-identical to `figures_en_v1/FigureS1_source.csv`).
"""
(SUPP / "Supplementary_Figure_S1_caption.md").write_text(fig_caption, encoding="utf-8")

# ---------------- Manifest ----------------
manifest = """# Supplementary material list, round-013 candidate 2, English Original Article v1 (IAOEH)

> Generated 2026-12-27. Corresponds to the Supplementary material list in `Manuscript_en_v1_IAOEH.md`. Generator: `_src/round013_material_agent/en_v1/build_supplementary_en_v1.py`. Verifier: `verify_supplementary_en_v1.py`. Data sources: stage 2 `results_stage2.json` and `matagent_panel.csv`.

| Item | File | Content | Data source |
|---|---|---|---|
| Supplementary Table S1 | `Supplementary_Table_S1_completeness_and_country_lists.md` | Country-level completeness for 31 countries x 2 severities in 2014 and 2024, completeness-threshold country lists, and main-sample, zero-reporting, missing and paired-sample country lists | `matagent_panel.csv`, `results_stage2.json` (`sample_flow`, `paired_fat_minus_ge4`, `change_2014_2024`) |
| Supplementary Table S2 | `Supplementary_Table_S2_annual_series_and_flags.md` | Annual sample sizes and flags 2014 to 2024, flag summary, annual median shares of the 21 categories for both severities | `annual_series`, `flags` |
| Supplementary Table S3 | `Supplementary_Table_S3_sensitivity_analyses.md` | 2024 completeness-threshold and FAT-count-threshold sensitivity, sum21 versus TOTAL denominator comparison by category, EU27_2020 aggregate reference | `sensitivity` |
| Supplementary Table S4 | `Supplementary_Table_S4_all_valid_pairs_and_tests.md` | All-valid within-country-year pairs in 2014 and 2024, all-valid cross-year changes, sign and permutation tests for all 21 categories | `paired_fat_minus_ge4`, `change_2014_2024` |
| Supplementary Table S5 | `Supplementary_Table_S5_STROBE_checklist.md` | English STROBE checklist, byte-identical to `STROBE_checklist_en_v1_IAOEH.md` | stage 3 `STROBE_checklist_en_v1_IAOEH.md` |
| Supplementary Figure S1 | `Supplementary_Figure_S1_sensitivity.png` and `.tif` | Two-panel sensitivity plot for the 2024 completeness threshold and FAT count threshold, 600 dpi | `figures_en_v1/FigureS1_source.csv` |
| Figure caption | `Supplementary_Figure_S1_caption.md` | English caption for Supplementary Fig. S1 | `figures_en_v1/figure_sources.json` |
| Source data | `Supplementary_Figure_S1_source.csv` | Source data for Supplementary Fig. S1, byte-identical to `figures_en_v1/FigureS1_source.csv` | `figures_en_v1/FigureS1_source.csv` |

Notes:

1. Supplementary Tables S1 to S5 are Markdown files and the source data is a CSV file, prepared for later typesetting and submission.
2. Supplementary Figure S1 is archived at 600 dpi without changing the figure content or source data.
3. Generation and verification did not modify `Manuscript_en_v1_IAOEH.md`, `STROBE_checklist_en_v1_IAOEH.md`, the `figures_en_v1/` directory, any stage 1 or stage 2 file, the public repository, the submission lock or the submission ledger.
"""
(SUPP / "Supplementary_Material_List.md").write_text(manifest, encoding="utf-8")

# ---------------- Chinese character check on all produced markdown ----------------
cjk = []
for p in sorted(SUPP.glob("*.md")):
    if p.name == "Supplementary_Table_S5_STROBE_checklist.md":
        continue  # byte-identical copy of the STROBE checklist, which cites one Chinese-named internal record file
    txt = p.read_text(encoding="utf-8")
    if any("\u4e00" <= ch <= "\u9fff" for ch in txt):
        cjk.append(p.name)
check("no_cjk_in_english_md", not cjk, cjk)

# hashes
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
(SRC / "build_supplementary_en_v1_check.json").write_text(
    json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"
)
print(f"checks={len(checks)} fails={len(fails)}")
for f in fails:
    print("FAIL:", f)
for name, meta in hashes.items():
    print(f"{name}\t{meta['bytes']}\t{meta['sha256'][:16]}")
sys.exit(1 if fails else 0)
