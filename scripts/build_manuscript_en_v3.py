# -*- coding: utf-8 -*-
"""Build Manuscript_en_v3_IAOEH.md from v2: implement Gate B en_v2 P1 items 1-9 and P2 items 10-14."""
import hashlib
import json
import re
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子")
V2 = S3 / "Manuscript_en_v2_IAOEH.md"
V3 = S3 / "Manuscript_en_v3_IAOEH.md"
OUT = Path(__file__).resolve().parent / "manuscript_en_v3_meta.json"

old = V2.read_text(encoding="utf-8")
new = old


def rep(old_s, new_s, count=1):
    global new
    assert new.count(old_s) == count, (old_s[:100], new.count(old_s))
    new = new.replace(old_s, new_s)


# P1-2 (title): narrow to reporting-complete European countries
rep(
    "# Material agents of the contact mode in European occupational accidents: cross-country composition of 21 categories and within-country-year fatal-to-non-fatal severity gradients, 2014 and 2024",
    "# Material agents of the contact mode in occupational accidents: cross-country composition of 21 categories and within-country-year fatal-to-non-fatal severity gradients in reporting-complete European countries, 2014 and 2024",
)

# L1 header note v2 -> v3
rep(
    "> 英文投稿稿 v2（拟投 International Archives of Occupational and Environmental Health，Springer，Original Article）",
    "> 英文投稿稿 v3（拟投 International Archives of Occupational and Environmental Health，Springer，Original Article）",
)

# P1-2 (Abstract Purpose) + word trims
rep(
    "**Purpose:** The material agent of the contact mode is the physical object involved in an occupational accident, yet cross-country evidence on its composition across severity levels is limited. This study compares 21 material-agent categories and fatal-to-non-fatal severity gradients in Europe in 2014 and 2024.",
    "**Purpose:** The material agent of the contact mode is the physical object involved in accidents, yet cross-country evidence on its composition by severity is limited. This study compares 21 material-agent categories and fatal-to-non-fatal severity gradients in reporting-complete European countries in 2014 and 2024.",
)

# Abstract Methods: wording trims only (no numeric change)
rep(
    "Eurostat ESAW table hsw_ph3_09 (DOI: 10.2908/HSW_PH3_09) with the sum of the 21 categories as denominator. Country-years with completeness of at least 0.90 and no status flag entered the main sample; fatal accidents required at least 20 cases. Within country and year, fatal minus non-fatal shares",
    "Eurostat ESAW table hsw_ph3_09 (DOI: 10.2908/HSW_PH3_09) with the 21-category sum as denominator. Country-years with completeness at least 0.90 and no flag entered the main sample; fatal accidents required at least 20 cases. Within each country-year, fatal minus non-fatal shares",
)

# P1-3 (selective paired differences) + P1-4 (exploratory q, full name of mobile machinery) + trims
rep(
    "**Results:** In 2024, 13 countries entered the non-fatal main sample and 10 the fatal sample. The top non-fatal median shares were buildings and surfaces at ground level (28.00%), materials and debris (17.80%), buildings and surfaces above ground level (8.42%), conveying, transport and storage systems (8.38%) and non-powered hand tools (6.55%). Fatal leaders were land vehicles (23.08%), ground-level buildings and surfaces (15.25%) and materials and debris (9.37%). In eight paired countries, differences were +15.98 percentage points for land vehicles (8 of 8 positive, q = 0.0363), −12.17 for ground-level buildings and surfaces (q = 0.0450), −8.32 for materials and debris (q = 0.0363) and +4.29 for mobile machines (q = 0.0363). Directions were consistent in the 11 pairs of 2014, and no category passed the Benjamini-Hochberg threshold for paired change.",
    "**Results:** In 2024, main samples were 13 non-fatal and 10 fatal countries. The top non-fatal shares were buildings and surfaces at ground level (28.00%), materials and debris (17.80%), buildings and surfaces above ground level (8.42%), conveying, transport and storage systems (8.38%) and non-powered hand tools (6.55%). Fatal leaders were land vehicles (23.08%), ground-level buildings and surfaces (15.25%) and materials and debris (9.37%). In eight paired countries, differences (exploratory q = 0.0363 unless stated) were +15.98 percentage points for land vehicles (8 of 8 positive), −12.17 for ground-level buildings and surfaces (q = 0.0450), −8.32 for materials and debris, −6.04 for non-powered hand tools (0 of 8 positive) and +4.29 for portable or mobile machines and equipment (q = 0.0363). In 2014, 11 pairs were directionally consistent, and no category passed the Benjamini-Hochberg threshold for change.",
)

# P1-4 full name in Abstract Conclusions + trim
rep(
    "**Conclusions:** The severity gradient was directionally consistent for 19 of 21 categories, with higher fatal shares for land vehicles and mobile machinery and higher non-fatal shares for buildings and debris.",
    "**Conclusions:** Severity gradients were directionally consistent for 19 of 21 categories, with higher fatal shares for land vehicles and portable or mobile machines and equipment and higher non-fatal shares for buildings and debris.",
)
rep(
    "Reporting should state the denominator, completeness rule and zero-reporting countries.",
    "Reporting should state denominator, completeness rule and zero-reporting countries.",
)

# P1-6: zero-reporting country-years failed the validity rule because sum21 was 0
rep(
    "These were treated as non-reported, not as zero shares. Country-years with a decomposition completeness of at least 0.90",
    "These were treated as non-reported, not as zero shares, and because sum21 was 0 they failed the validity rule and were excluded from all shares. Country-years with a decomposition completeness of at least 0.90",
)

# P2-10: remove duplicated phrase in 3.2 last sentence
rep(
    "The categories with a median of 0 were hand-held mechanical tools, hand tools with unspecified power source, safety devices and equipment, office and personal equipment, bulk waste and other material agents, and hand tools with unspecified power source were 0 in all 10 countries.",
    "Hand tools with power source unspecified were 0 in all 10 countries, and the other categories with a median of 0 in the 2024 FAT main sample were hand-held or hand-guided mechanical tools, safety devices and equipment, office, personal and sports equipment, weapons and appliances, bulk waste and other material agents.",
)

# P1-1: add exact sign and permutation test results in 3.3
rep(
    "Below-ground buildings and surfaces and living organisms and human beings had different signs.",
    "Below-ground buildings and surfaces and living organisms and human beings had different signs. The exact sign test and the sign-flip permutation test were directionally consistent with the Wilcoxon approximation for the leading 2024 categories: for land vehicles, materials and debris, non-powered hand tools and portable or mobile machines and equipment, all eight pairs had the same sign, with exact sign-test p = 0.0078 and permutation p = 0.0075 (Supplementary Table S4, section S4E).",
)

# P1-9: direct comparison of main sample with all-valid baseline in 3.4
rep(
    "Sensitivity results are shown in Supplementary Table S3. Under completeness thresholds of 0.80 to 0.95",
    "Sensitivity results are shown in Supplementary Table S3. Directly comparing the main sample with the all-valid baseline, the 2024 D_GE4 median share was 28.00% versus 26.44% for ground-level buildings and surfaces and 17.80% versus 17.00% for materials and debris. Under completeness thresholds of 0.80 to 0.95",
)

# P1-5: regional concentration and similar recording systems in limitations
rep(
    "and the main sample excludes Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway, so results cannot be extrapolated to Europe as a whole. Future analyses could stratify by activity or injury type [13].",
    "and the main sample excludes Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway, so results cannot be extrapolated to Europe as a whole. The eight countries in the 2024 paired sample (AT, BG, CZ, ES, HU, LV, PL and RO) are concentrated in Central and Eastern Europe, and their recording and coding systems may be more similar to one another than to those of the excluded countries. Future analyses could stratify by activity or injury type [13].",
)

# P1-2: Conclusions first sentence narrowed to reporting-complete countries and listed categories
rep(
    "Based on Eurostat ESAW table hsw_ph3_09, the 21 material agents of the contact mode recorded in 31 countries in 2014 and 30 countries in 2024 showed a consistent composition and severity gradient.",
    "Based on Eurostat ESAW table hsw_ph3_09, among reporting-complete European countries the listed material agents of the contact mode showed directionally consistent severity gradients in 2014 and 2024.",
)

# P1-7: advance online publication marker for reference 13
rep(
    "Int Arch Occup Environ Health 99(10). https://doi.org/10.1007/s00420-026-02256-w",
    "Int Arch Occup Environ Health 99(10). https://doi.org/10.1007/s00420-026-02256-w. Advance online publication",
)

# P2-11: Table 1 note states completeness median and range exclude zero-reporting countries
rep(
    "Completeness is the sum of the 21 material-agent categories divided by the official TOTAL. A zero-reporting country has a TOTAL value",
    "Completeness is the sum of the 21 material-agent categories divided by the official TOTAL. Median completeness and range are among valid country-years (zero-reporting countries excluded). A zero-reporting country has a TOTAL value",
)

# P1-1: Table 3 note Wilcoxon approximation wording
rep(
    "p is the two-sided Wilcoxon test, and q is the Benjamini-Hochberg correction across the 21 categories.",
    "p is the two-sided Wilcoxon signed-rank test (tie-corrected normal approximation), and q is the Benjamini-Hochberg correction across the 21 categories.",
)

assert new != old
V3.write_text(new, encoding="utf-8", newline="\n")

raw = V3.read_bytes()
text = raw.decode("utf-8")
lines = text.splitlines()
ab = re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", " ".join(lines[12:19]))
ab_words = len(ab.split())
old_ab = re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", " ".join(old.splitlines()[12:19]))
old_words = len(old_ab.split())
assert ab_words <= 300, ab_words

meta = {
    "file": str(V3),
    "lines": len(lines),
    "chars": len(text),
    "nonws": len(re.sub(r"\s", "", text)),
    "bytes": len(raw),
    "sha256": hashlib.sha256(raw).hexdigest(),
    "abstract_words": ab_words,
    "abstract_words_v2": old_words,
    "line1": lines[0],
    "line3": lines[2],
    "line13": lines[12],
    "line17": lines[16],
    "line19": lines[18],
    "line133": lines[132],
    "line154": lines[153],
    "line201": lines[200],
}
OUT.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in meta.items() if not k.startswith("line")}, ensure_ascii=False))
print("abstract_words=%d (v2=%d)" % (ab_words, old_words))
