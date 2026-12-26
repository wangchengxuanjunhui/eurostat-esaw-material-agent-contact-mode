# -*- coding: utf-8 -*-
"""Independent verification of STROBE_checklist_en_v4_IAOEH.md against Manuscript_en_v4_IAOEH.md and stage 2 results."""
import hashlib
import json
import re
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子")
S2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat接触方式材料因子")
MD = S3 / "Manuscript_en_v4_IAOEH.md"
CK = S3 / "STROBE_checklist_en_v4_IAOEH.md"

checks = []
fails = []


def check(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        fails.append(f"{name}: {detail}")


raw = MD.read_bytes()
text = raw.decode("utf-8")
lines = text.splitlines()
ck = CK.read_text(encoding="utf-8")
sha = hashlib.sha256(raw).hexdigest()

check("manuscript_lines_218", len(lines) == 218, len(lines))
check("manuscript_chars_40287", len(text) == 40287, len(text))
check("manuscript_nonws_33940", len(re.sub(r"\s", "", text)) == 33940, len(re.sub(r"\s", "", text)))
check("manuscript_bytes_40471", len(raw) == 40471, len(raw))
check("manuscript_sha", sha == "d2ec62f13c9c75175426bda1c0a2500cd29d96c935e673e22384aa9ed80e3f29", sha)

title = re.search(r"^# (.+)$", text, re.M).group(1)
check("title_text", "Material agents of the contact mode" in title and "severity gradients" in title and "reporting-complete European countries" in title, title)
ab = re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", " ".join(lines[12:19]))
ab_words = len(ab.split())
check("abstract_words_297", ab_words == 297, ab_words)
check("header_abstract_297", "297 whitespace-delimited words" in ck)
check("header_stats", "218 lines" in ck and "40,287 characters" in ck and "33,940 non-whitespace" in ck and "40,471 bytes" in ck and sha in ck)
check("header_manuscript_v4", "Manuscript_en_v4_IAOEH.md" in ck and "Manuscript_en_v3_IAOEH.md" not in ck)
refs = re.findall(r"^(\d+)\. (.+)$", text, re.M)
check("refs_14_seq", [int(n) for n, _ in refs] == list(range(1, 15)), [n for n, _ in refs])
check("selfcite_iaoeh_3", all(k in text for k in ["Heimonen A", "Moon J", "Benkhalifa A"]))
check("ref13_advance_online", "Advance online publication" in lines[132])
check("header_selfcite", "three IAOEH self-citations [9][12][13]" in ck)
check("tab2_rows_21", sum(1 for i in range(158, 181) if lines[i].startswith("| MAT_")) == 21)
check("tab3_rows_12", sum(1 for i in range(186, 200) if lines[i].startswith("| MAT_")) == 12)
check("tab1_rows_11", sum(1 for i in range(141, 152) if lines[i].startswith("| ")) == 11)
check("fig_legends_3", [i + 1 for i, l in enumerate(lines) if l.startswith("**Fig.")] == [205, 207, 209])
check("supp_items_6", [i + 1 for i, l in enumerate(lines) if l.startswith("- Supplementary")] == [213, 214, 215, 216, 217, 218])
check("decl_items_9", [i + 1 for i, l in enumerate(lines) if l.startswith("**") and 99 < i < 118] == [101, 103, 105, 107, 109, 111, 113, 115, 117])

rows = re.findall(r"^\| (\d+[a-e]?) \| .*$", ck, flags=re.M)
expected = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11", "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b", "14c", "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"]
check("strobe_rows_34", len(rows) == 34, len(rows))
check("strobe_ids_exact", rows == expected, rows)
statuses = re.findall(r"^\| (\d+[a-e]?) \|[^|]*\|[^|]*\| (Reported|Partial|Pending|N/A) \|", ck, flags=re.M)
status_map = {k: v for k, v in statuses}
check("strobe_status_entries_34", len(statuses) == 34, len(statuses))
counts = {s: sum(1 for _, v in statuses if v == s) for s in ["Reported", "Partial", "Pending", "N/A"]}
check("strobe_counts", counts == {"Reported": 33, "Partial": 0, "Pending": 0, "N/A": 1}, counts)
check("strobe_1a_reported", status_map.get("1a") == "Reported", status_map.get("1a"))
check("strobe_na_6b", status_map.get("6b") == "N/A", status_map.get("6b"))
check("strobe_coverage_text", "33 of 33 = 100.0%" in ck and "33 of 34 = 97.1%" in ck)
check("strobe_1a_evidence", "Abstract Methods L15 names the design as a descriptive cross-sectional comparison" in ck and "two cross-sections (2014 and 2024)" in ck)
check("strobe_1a_old_action_gone", "Action before submission" not in ck and "32 of 33" not in ck and "32 of 34" not in ck)
check("strobe_1b_updated", "cross-sectional design term is present in Methods L15" in ck)
check("strobe_v4_revision_note", "Version v4 implements the remaining wording-level Gate B en_v3 items" in ck)
check("summary_reported_33", "| Reported | 33 | 1a 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 22 |" in ck)
check("summary_partial_0", "| Partial | 0 | none |" in ck)
check("old_region_phrase_gone", "concentrated in Central and Eastern Europe" not in ck)
check("new_region_phrase_present", "predominantly in Central and Eastern Europe (seven of the eight, with Spain excepted)" in ck)
check("threshold_basis_present", "the 0.90 threshold was set in the analysis plan as the primary cut-off" in ck and "set in the analysis plan as the primary cut-off" in ck)
check("abstract_change_wording", "threshold for 2014-2024 change" in ck)
check("several_large_countries_phrase", "several large countries, including Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway" in ck)

pos_rows = re.findall(r"^\| (\d+[a-e]?) \|[^|]*\| ([^|]*) \| (?:Reported|Partial|Pending|N/A) \|", ck, flags=re.M)
check("pos_rows_34", len(pos_rows) == 34, len(pos_rows))
anchor_count = 0
for sid, pos in pos_rows:
    for lo, hi in re.findall(r"L(\d+)-L(\d+)", pos):
        check(f"range_{sid}_{lo}_{hi}", 1 <= int(lo) <= int(hi) <= 218, pos)
    for n in re.findall(r"L(\d+)(?!\d)", pos):
        anchor_count += 1
        check(f"anchor_range_{sid}_{n}", 1 <= int(n) <= 218, pos)
check("anchor_count_positive", anchor_count > 100, anchor_count)

key_expect = {
    3: ["Material agents of the contact mode", "severity gradients", "2014 and 2024", "reporting-complete European countries"],
    13: ["**Purpose:**", "21 material-agent categories", "2014 and 2024", "reporting-complete European countries"],
    15: ["**Methods:**", "descriptive cross-sectional comparison", "two cross-sections (2014 and 2024)", "hsw_ph3_09", "10.2908/HSW_PH3_09", "0.90", "at least 20 cases", "2,000-resample bootstrap", "Wilcoxon", "Benjamini-Hochberg"],
    17: ["**Results:**", "28.00%", "17.80%", "23.08%", "15.98", "0.0363", "−12.17", "−8.32", "+4.29", "11 pairs", "exploratory q = 0.0363 unless stated", "−6.04 for non-powered hand tools (0 of 8 positive)", "portable or mobile machines and equipment", "2014-2024 change"],
    19: ["**Conclusions:**", "19 of 21 categories", "No trend is inferred", "not extrapolated to Europe", "portable or mobile machines and equipment"],
    25: ["2.9 million deaths", "320,000", "[1]", "[2]", "[3]"],
    29: ["11% to 87%", "[12]", "34,699", "[13]"],
    31: ["descriptive ecological analysis", "STROBE", "[14]", "31 countries in 2014 and 30 countries in 2024"],
    37: ["hsw_ph3_09", "21 October 2026", "26 December 2026", "31 countries", "activity TOTAL"],
    43: ["sum21 divided by TOTAL", "NSP or UNK", "95.61%", "98.99%"],
    47: ["zero-reporting country-year", "failed the validity rule", "sum21 was 0", "0.90", "set in the analysis plan as the primary cut-off", "at least 20 accidents", "2020 had breaks in 29 countries"],
    51: ["20261226", "Wilcoxon", "exact sign test", "20,000-draw", "Benjamini-Hochberg", "8 and 11 pairs", "Python 3.14", "not registered"],
    55: ["761,309", "4.69%", "36.95%", "78.05%", "80.40%", "only TOTAL aggregates were used"],
    61: ["1,562", "29 countries", "91.5", "402", "23 were valid"],
    65: ["28.00%", "17.80%", "8.42%", "8.38%", "6.55%", "69.15%", "23.08%", "15.25%", "9.37%", "59.64%", "Hand tools with power source unspecified were 0 in all 10 countries"],
    67: ["23.90%", "20.80%", "26.25%", "12.50%", "66.42%", "60.62%"],
    71: ["15.98", "0.0143", "0.0363", "−12.17", "0.0450", "4.29", "21.63", "0.0202", "Nineteen categories", "exact sign-test p = 0.0078", "permutation p = 0.0075", "Supplementary Table S4, section S4E"],
    73: ["16.97", "−9.80", "−11.20", "23 pairs"],
    77: ["2.44", "0.0052", "0.1088", "−5.77", "0.9679"],
    79: ["28.00% versus 26.44%", "17.80% versus 17.00%", "EU27_2020", "35.19%", "56.15%", "37.25%", "52.27%", "26.44% to 28.33%"],
    83: ["not extrapolated to Europe", "no category passed", "no trend"],
    85: ["interpretive inference", "no contact mode or injury type"],
    89: ["761,309", "35.19% to 56.15%", "11% to 87%"],
    91: ["does not support a trend claim", "two cross-sections", "29 countries had breaks in 2020"],
    93: ["This study has limitations", "13 countries", "10 for FAT", "8 pairs", "cannot be extrapolated to Europe", "predominantly in Central and Eastern Europe (seven of the eight, with Spain excepted)", "several large countries, including Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway"],
    97: ["28.00%", "23.08%", "no trend is inferred", "not extrapolated to Europe", "among reporting-complete European countries", "directionally consistent severity gradients in 2014 and 2024"],
    101: ["Ethics approval"],
    105: ["Funding"],
    107: ["Competing interests"],
    109: ["Data availability", "github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode"],
    111: ["Code availability"],
    113: ["Author contributions"],
    115: ["Use of artificial intelligence"],
    117: ["STROBE", "Supplementary Material S5"],
    133: ["Benkhalifa A (2026)", "Advance online publication"],
    154: ["zero-reporting country", "No status flags", "Median completeness and range are among valid country-years (zero-reporting countries excluded)."],
    182: ["sum of the 21 material-agent categories", "inclusive method"],
    201: ["Benjamini-Hochberg", "Supplementary Table S4", "tie-corrected normal approximation"],
    205: ["**Fig. 1**", "0.90 threshold"],
    207: ["**Fig. 2**", "n = 13"],
    209: ["**Fig. 3**", "n = 8"],
}
for ln, needles in key_expect.items():
    for needle in needles:
        check(f"line_{ln}_{needle[:24]}", needle in lines[ln - 1], lines[ln - 1][:80])

check("line15_design_term", "cross-sectional" in lines[14].lower() and "two cross-sections" in lines[14], lines[14][:100])
check("title_no_design_term", "cross-sectional" not in title.lower(), title)
check("abstract_design_term", "cross-sectional" in ab.lower() and "two cross-sections" in ab, ab[:80])

data = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
flag_total = sum(int(v["total"]) for v in data["flags"].values())
flag_breakdown = {k: int(v["total"]) for k, v in data["flags"].items() if int(v["total"]) > 0}
check("flags_total_1562", flag_total == 1562, flag_total)
check("flags_breakdown", flag_breakdown == {"2017": 132, "2019": 44, "2020": 1276, "2022": 44, "2023": 66}, flag_breakdown)
check("checklist_mentions_1562", "1,562 b-flagged cells" in ck)

check("ck_no_cn_semicolon", "；" not in ck)
check("ck_no_ascii_semicolon", ";" not in ck)
check("ck_no_curly_quotes", "“" not in ck and "”" not in ck)
check("ck_no_ellipsis", "……" not in ck and "..." not in ck)
check("ck_no_em_dash_pair", "——" not in ck)
check("ck_no_typo_L3", "L3.4" not in ck and "L3.2" not in ck)
check("ck_mentions_verifier", "verify_strobe_en_v4.py" in ck)

result = {
    "checklist": str(CK),
    "checklist_sha256": hashlib.sha256(CK.read_bytes()).hexdigest(),
    "manuscript_sha256": sha,
    "checks_total": len(checks),
    "failures": len(fails),
    "failed": fails,
    "status_counts": counts,
    "flag_breakdown": flag_breakdown,
    "flag_total": flag_total,
    "status": "PASS" if not fails else "FAIL",
}
out = S3 / "verify_strobe_en_v4.json"
out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"checks={len(checks)} failures={len(fails)} status={result['status']}")
print(f"checklist_sha256={result['checklist_sha256']}")
print(f"flag_total={flag_total} breakdown={flag_breakdown}")
for f in fails:
    print("FAIL:", f)
raise SystemExit(0 if not fails else 1)
