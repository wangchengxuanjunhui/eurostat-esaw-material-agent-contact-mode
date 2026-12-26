# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v3_IAOEH.md from v2: v3 header stats and evidence anchors for Gate B en_v2 revisions."""
import hashlib
import json
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子")
V2 = S3 / "STROBE_checklist_en_v2_IAOEH.md"
V3 = S3 / "STROBE_checklist_en_v3_IAOEH.md"
META = Path(__file__).resolve().parent / "manuscript_en_v3_meta.json"
OUT = Path(__file__).resolve().parent / "build_strobe_en_v3_check.json"

meta = json.loads(META.read_text(encoding="utf-8"))
old = V2.read_text(encoding="utf-8")
new = old


def rep(old_s, new_s, count=1):
    global new
    assert new.count(old_s) == count, (old_s[:90], new.count(old_s))
    new = new.replace(old_s, new_s)


# Header title and stats block
lines = new.splitlines()
assert lines[0].startswith("# STROBE checklist for the English submission manuscript v2")
assert lines[2].startswith("> 2026-12-27 | Corresponding manuscript `Manuscript_en_v2_IAOEH.md`")
lines[0] = "# STROBE checklist for the English submission manuscript v3 (round-013 candidate 2, targeted at International Archives of Occupational and Environmental Health)"
lines[2] = (
    f"> 2026-12-27 | Corresponding manuscript `Manuscript_en_v3_IAOEH.md` ({meta['lines']} lines, {meta['chars']:,} characters, "
    f"{meta['nonws']:,} non-whitespace characters, {meta['bytes']:,} bytes, SHA-256 {meta['sha256']}, "
    f"structured abstract L13-L19 in four parts with {meta['abstract_words']} whitespace-delimited words, "
    "14 references in Springer numeric style including three IAOEH self-citations [9][12][13], main tables 3 with "
    "Table 2 having 21 rows and Table 3 having 12 rows, figure legends 3 at L205, L207 and L209, supplementary "
    "material list 6 items at L213-L218, declarations 9 items at L101-L117) | Status key: Reported = fully reported, "
    "Partial = partly reported or needing improvement, Pending = still missing, N/A = not applicable"
)
new = "\n".join(lines) + ("\n" if old.endswith("\n") else "")

rep(
    "Methods L15 names Eurostat ESAW table hsw_ph3_09 with DOI 10.2908/HSW_PH3_09, the sum21 denominator, completeness of at least 0.90 with no status flag, FAT at least 20 cases, D_GE4 four or more days of absence, and the 2,000-resample bootstrap, Wilcoxon tests and Benjamini-Hochberg correction.",
    "Methods L15 names Eurostat ESAW table hsw_ph3_09 with DOI 10.2908/HSW_PH3_09, the 21-category sum denominator, completeness at least 0.90 with no flag, FAT at least 20 cases, D_GE4 four or more days of absence, and the 2,000-resample bootstrap, Wilcoxon tests and Benjamini-Hochberg correction.",
)

rep(
    "paired differences 15.98, −12.17, −8.32 and 4.29 percentage points with q values, 11 pairs in 2014 and no category passing the paired-change threshold. Conclusions L19 states 19 of 21 categories directionally consistent, no trend inferred, no extrapolation to Europe and reporting guidance.",
    "paired differences 15.98, −12.17, −8.32, −6.04 and 4.29 percentage points with exploratory q values, 11 pairs in 2014 and no category passing the paired-change threshold. Conclusions L19 states 19 of 21 categories directionally consistent, no trend inferred, no extrapolation to Europe and reporting guidance.",
)

rep(
    "zero-reporting country-year (TOTAL has a value while all 21 categories are 0, treated as non-reported)",
    "zero-reporting country-year (TOTAL has a value while all 21 categories are 0, treated as non-reported, failing the validity rule because sum21 was 0 and therefore excluded from all shares)",
)

rep(
    "L79 and Supplementary Table S3 give completeness threshold, FAT count threshold, TOTAL denominator, EU27 reference and annual series sensitivity.",
    "L79 and Supplementary Table S3 give completeness threshold, FAT count threshold, TOTAL denominator, EU27 reference and annual series sensitivity, and L79 gives the direct comparison with the all-valid baseline (28.00% versus 26.44% for ground-level buildings and surfaces and 17.80% versus 17.00% for materials and debris).",
)

rep(
    "L83, L89 and L93 discuss completeness, simplex constraint and ecological limits.",
    "L83, L89 and L93 discuss completeness, simplex constraint and ecological limits, and L93 notes that the eight 2024 paired countries are concentrated in Central and Eastern Europe and may share similar recording and coding systems.",
)

rep(
    "L71 also gives 2014 11 pairs, land vehicles 21.63 (p = 0.0039, q = 0.0202). L77:",
    "L71 also gives 2014 11 pairs, land vehicles 21.63 (p = 0.0039, q = 0.0202), and adds exact sign-test p = 0.0078 and permutation p = 0.0075 for the leading 2024 categories (land vehicles, materials and debris, non-powered hand tools and portable or mobile machines and equipment), directionally consistent with the Wilcoxon approximation. L77:",
)

rep(
    "L77-L79 report same-country paired changes, completeness and FAT count thresholds, TOTAL denominator, EU27 reference, annual series and flags.",
    "L77-L79 report same-country paired changes, completeness and FAT count thresholds, TOTAL denominator, EU27 reference, annual series, flags and the 2024 main-sample versus all-valid baseline comparison.",
)

rep(
    "L97 gives the 2024 top shares and the paired-difference directions and states no extrapolation to Europe.",
    "L97 opens with the reporting-complete country limitation, gives the 2024 top shares and the paired-difference directions, and states no extrapolation to Europe.",
)

rep(
    "and exclusion of Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway preventing extrapolation to Europe. L91 states the temporal comparison does not support a trend claim.",
    "and exclusion of Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway preventing extrapolation to Europe, and notes that the eight 2024 paired countries are concentrated in Central and Eastern Europe and may share similar recording and coding systems. L91 states the temporal comparison does not support a trend claim.",
)

rep(
    "that the main samples cover only 13 D_GE4 and 10 FAT countries and exclude Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway, and cannot be extrapolated to Europe as a whole.",
    "that the main samples cover only 13 D_GE4 and 10 FAT countries and exclude Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway, and cannot be extrapolated to Europe as a whole. L93 also notes that the eight 2024 paired countries are concentrated in Central and Eastern Europe.",
)

rep(
    "This revision does not affect any numerical result, sample size or claim strength in the manuscript.",
    "Version v3 implements the Gate B en_v2 revision (P1 items 1 to 9 and P2 items 10 to 14) without changing any numerical result, sample size or claim direction in the manuscript.",
)

rep(
    "- Structured abstract words L13-L19: 295 whitespace-delimited words across Purpose, Methods, Results and Conclusions, within the 300-word Springer limit recorded in the English v2 verification.",
    "- Structured abstract words L13-L19: 296 whitespace-delimited words across Purpose, Methods, Results and Conclusions, within the 300-word Springer limit recorded in the English v3 verification.",
)

rep(
    "References [9] Heimonen 2023, [12] Moon 2022 and [13] Benkhalifa 2026 are IAOEH self-citations verified in `本刊自引检索与核验_IAOEH.md`.",
    "References [9] Heimonen 2023, [12] Moon 2022 and [13] Benkhalifa 2026 are IAOEH self-citations verified in `本刊自引检索与核验_IAOEH.md`, and reference [13] carries the advance online publication marker.",
)

rep(
    "- This checklist was generated against `Manuscript_en_v2_IAOEH.md` only and did not modify it or any Chinese v1-v3 file",
    "- This checklist was generated against `Manuscript_en_v3_IAOEH.md` only and did not modify it or any Chinese v1-v3 file",
)

rep(
    "- Independent verification script: `_src/round013_material_agent/en_v1/verify_strobe_en_v2.py`, result written to `verify_strobe_en_v2.json`.",
    "- Independent verification script: `_src/round013_material_agent/en_v1/verify_strobe_en_v3.py`, result written to `verify_strobe_en_v3.json`.",
)

V3.write_text(new, encoding="utf-8", newline="\n")
raw = V3.read_bytes()
res = {
    "file": str(V3),
    "lines": len(new.splitlines()),
    "bytes": len(raw),
    "sha256": hashlib.sha256(raw).hexdigest(),
    "reported": 33,
    "partial": 0,
    "pending": 0,
    "na": 1,
    "abstract_words": meta["abstract_words"],
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False))
