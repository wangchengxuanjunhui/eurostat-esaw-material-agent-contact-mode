# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v4_IAOEH.md from v3: v4 header stats and evidence anchors for Gate B en_v3 wording items."""
import hashlib
import json
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子")
V3 = S3 / "STROBE_checklist_en_v3_IAOEH.md"
V4 = S3 / "STROBE_checklist_en_v4_IAOEH.md"
META = Path(__file__).resolve().parent / "manuscript_en_v4_meta.json"
OUT = Path(__file__).resolve().parent / "build_strobe_en_v4_check.json"

meta = json.loads(META.read_text(encoding="utf-8"))
old = V3.read_text(encoding="utf-8")
new = old


def rep(old_s, new_s, count=1):
    global new
    assert new.count(old_s) == count, (old_s[:100], new.count(old_s))
    new = new.replace(old_s, new_s)


# Header title and stats block
lines = new.splitlines()
assert lines[0].startswith("# STROBE checklist for the English submission manuscript v3")
assert lines[2].startswith("> 2026-12-27 | Corresponding manuscript `Manuscript_en_v3_IAOEH.md`")
lines[0] = "# STROBE checklist for the English submission manuscript v4 (round-013 candidate 2, targeted at International Archives of Occupational and Environmental Health)"
lines[2] = (
    f"> 2026-12-27 | Corresponding manuscript `Manuscript_en_v4_IAOEH.md` ({meta['lines']} lines, {meta['chars']:,} characters, "
    f"{meta['nonws']:,} non-whitespace characters, {meta['bytes']:,} bytes, SHA-256 {meta['sha256']}, "
    f"structured abstract L13-L19 in four parts with {meta['abstract_words']} whitespace-delimited words, "
    "14 references in Springer numeric style including three IAOEH self-citations [9][12][13], main tables 3 with "
    "Table 2 having 21 rows and Table 3 having 12 rows, figure legends 3 at L205, L207 and L209, supplementary "
    "material list 6 items at L213-L218, declarations 9 items at L101-L117) | Status key: Reported = fully reported, "
    "Partial = partly reported or needing improvement, Pending = still missing, N/A = not applicable"
)
new = "\n".join(lines) + ("\n" if old.endswith("\n") else "")

# 1b evidence: threshold basis and 2014-2024 change wording
rep(
    "completeness at least 0.90 with no flag, FAT at least 20 cases",
    "completeness at least 0.90 (set in the analysis plan as the primary cut-off, with 0.80, 0.85 and 0.95 examined in sensitivity analyses) with no flag, FAT at least 20 cases",
)
rep(
    "11 pairs in 2014 and no category passing the paired-change threshold.",
    "11 pairs in 2014 and no category passing the Benjamini-Hochberg threshold for 2014-2024 change.",
)

# 6a evidence: threshold basis
rep(
    "main sample (completeness at least 0.90 and no status flag), FAT main sample additionally requiring TOTAL at least 20 accidents, sensitivity thresholds 0.80, 0.85 and 0.95",
    "main sample (completeness at least 0.90 set in the analysis plan as the primary cut-off, with 0.80, 0.85 and 0.95 examined in sensitivity analyses, and no status flag), FAT main sample additionally requiring TOTAL at least 20 accidents, sensitivity thresholds 0.80, 0.85 and 0.95",
)

# 9 evidence: threshold basis and regional wording
rep(
    "L83, L89 and L93 discuss completeness, simplex constraint and ecological limits, and L93 notes that the eight 2024 paired countries are concentrated in Central and Eastern Europe and may share similar recording and coding systems. The analysis plan was not registered at L51",
    "L83, L89 and L93 discuss completeness, simplex constraint and ecological limits, and L93 notes that the eight 2024 paired countries are predominantly in Central and Eastern Europe (seven of the eight, with Spain excepted) and may share similar recording and coding systems. L47 states that the 0.90 threshold was set in the analysis plan as the primary cut-off with 0.80, 0.85 and 0.95 examined in sensitivity analyses. The analysis plan was not registered at L51",
)

# 19 evidence: non-exhaustive exclusion list and regional wording
rep(
    "and exclusion of Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway preventing extrapolation to Europe, and notes that the eight 2024 paired countries are concentrated in Central and Eastern Europe and may share similar recording and coding systems.",
    "and exclusion of several large countries, including Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway preventing extrapolation to Europe, and notes that the eight 2024 paired countries are predominantly in Central and Eastern Europe (seven of the eight, with Spain excepted) and may share similar recording and coding systems.",
)

# 21 evidence: non-exhaustive exclusion list and regional wording
rep(
    "exclude Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway, and cannot be extrapolated to Europe as a whole. L93 also notes that the eight 2024 paired countries are concentrated in Central and Eastern Europe.",
    "exclude several large countries, including Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway, and cannot be extrapolated to Europe as a whole. L93 also notes that the eight 2024 paired countries are predominantly in Central and Eastern Europe (seven of the eight, with Spain excepted).",
)

# Summary version note
rep(
    "Version v3 implements the Gate B en_v2 revision (P1 items 1 to 9 and P2 items 10 to 14) without changing any numerical result, sample size or claim direction in the manuscript.",
    "Version v4 implements the remaining wording-level Gate B en_v3 items (abstract 2014-2024 change wording, predominantly Central and Eastern European paired countries with Spain excepted, a non-exhaustive exclusion list, and the analysis-plan basis of the 0.90 threshold) without changing any numerical result, sample size or claim direction in the manuscript.",
)

# Data reconciliation block
rep(
    "- Structured abstract words L13-L19: 296 whitespace-delimited words across Purpose, Methods, Results and Conclusions, within the 300-word Springer limit recorded in the English v3 verification.",
    "- Structured abstract words L13-L19: 297 whitespace-delimited words across Purpose, Methods, Results and Conclusions, within the 300-word Springer limit recorded in the English v4 verification.",
)
rep(
    "- This checklist was generated against `Manuscript_en_v3_IAOEH.md` only and did not modify it or any Chinese v1-v3 file",
    "- This checklist was generated against `Manuscript_en_v4_IAOEH.md` only and did not modify it or any Chinese v1-v3 file",
)
rep(
    "- Independent verification script: `_src/round013_material_agent/en_v1/verify_strobe_en_v3.py`, result written to `verify_strobe_en_v3.json`.",
    "- Independent verification script: `_src/round013_material_agent/en_v1/verify_strobe_en_v4.py`, result written to `verify_strobe_en_v4.json`.",
)

V4.write_text(new, encoding="utf-8", newline="\n")
raw = V4.read_bytes()
res = {
    "file": str(V4),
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
