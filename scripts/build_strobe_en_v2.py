# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v2_IAOEH.md from v1: 1a resolved to Reported, v2 header stats updated."""
import hashlib
import json
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子")
V1 = S3 / "STROBE_checklist_en_v1_IAOEH.md"
V2 = S3 / "STROBE_checklist_en_v2_IAOEH.md"
META = Path(__file__).resolve().parent / "manuscript_en_v2_meta.json"
OUT = Path(__file__).resolve().parent / "build_strobe_en_v2_check.json"

meta = json.loads(META.read_text(encoding="utf-8"))
old = V1.read_text(encoding="utf-8")
new = old

def rep(old_s, new_s, count=1):
    global new
    assert new.count(old_s) == count, (old_s[:80], new.count(old_s))
    new = new.replace(old_s, new_s)

OLD_HEAD = (
    "# STROBE checklist for the English submission manuscript v1 (round-013 candidate 2, targeted at International Archives of Occupational and Environmental Health)\n\n"
    "> 2026-12-27 | Corresponding manuscript `Manuscript_en_v1_IAOEH.md` (218 lines, 38,814 characters, 32,675 non-whitespace characters, 38,998 bytes, SHA-256 dcc98692403acf496f8d8e30049221e20640fa6cedd69ef3d613578a0ecc64fa, structured abstract L13-L19 in four parts with 284 whitespace-delimited words, 14 references in Springer numeric style including three IAOEH self-citations [9][12][13], main tables 3 with Table 2 having 21 rows and Table 3 having 12 rows, figure legends 3 at L205, L207 and L209, supplementary material list 6 items at L213-L218, declarations 9 items at L101-L117) | Status key: Reported = fully reported, Partial = partly reported or needing improvement, Pending = still missing, N/A = not applicable"
)
NEW_HEAD = (
    "# STROBE checklist for the English submission manuscript v2 (round-013 candidate 2, targeted at International Archives of Occupational and Environmental Health)\n\n"
    f"> 2026-12-27 | Corresponding manuscript `Manuscript_en_v2_IAOEH.md` ({meta['lines']} lines, {meta['chars']:,} characters, {meta['nonws']:,} non-whitespace characters, {meta['bytes']:,} bytes, SHA-256 {meta['sha256']}, structured abstract L13-L19 in four parts with {meta['abstract_words']} whitespace-delimited words, 14 references in Springer numeric style including three IAOEH self-citations [9][12][13], main tables 3 with Table 2 having 21 rows and Table 3 having 12 rows, figure legends 3 at L205, L207 and L209, supplementary material list 6 items at L213-L218, declarations 9 items at L101-L117) | Status key: Reported = fully reported, Partial = partly reported or needing improvement, Pending = still missing, N/A = not applicable"
)
rep(OLD_HEAD, NEW_HEAD)

OLD_1A = "| 1a | Indicate the study design with a common term in the title or abstract | Title L3, Abstract L13-L19, Section 1 L31 | Partial | The design term appears in the body (L31 states that this is a descriptive ecological analysis), but neither the title L3 nor the structured abstract L13-L19 names the design with a common term such as cross-sectional. The Chinese v2 revision had added the cross-sectional wording to its abstracts, and the English abstract written for IAOEH dropped that phrase. Action before submission: add a cross-sectional label to Abstract Methods L15 in manuscript v2, then re-verify this row as Reported. |"
NEW_1A = "| 1a | Indicate the study design with a common term in the title or abstract | Title L3, Abstract L13-L19, Section 1 L31 | Reported | Abstract Methods L15 names the design as a descriptive cross-sectional comparison using two cross-sections (2014 and 2024), and the body at L31 describes the study as a descriptive ecological analysis. The title L3 does not contain a design term, so this item is satisfied through the abstract. |"
rep(OLD_1A, NEW_1A)

rep("No separate limitations sentence appears in the abstract, and the design term is missing (see 1a).",
    "No separate limitations sentence appears in the abstract, and the cross-sectional design term is present in Methods L15 (see 1a).")

rep("| Reported | 32 | 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 22 |\n| Partial | 1 | 1a |\n| Pending | 0 | none |\n| N/A | 1 | 6b (not a matched-participant design) |",
    "| Reported | 33 | 1a 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 22 |\n| Partial | 0 | none |\n| Pending | 0 | none |\n| N/A | 1 | 6b (not a matched-participant design) |")

OLD_COV = "Coverage: among the 33 applicable sub-items, Reported is 32 of 33 = 97.0%. Among all 34 sub-items, Reported is 32 of 34 = 94.1%. The single Partial item 1a concerns the missing common design term in the English title or abstract. The Chinese v2 and v3 manuscripts had added the cross-sectional wording to both abstracts, and the English IAOEH abstract L15 does not carry it. Recommendation for manuscript v2 before submission: add two cross-sections to Abstract Methods L15, then re-run this checklist and re-verify 1a as Reported so that Reported reaches 33 of 33 applicable and 33 of 34 overall. This gap does not affect any numerical result, sample size or claim strength in the manuscript."
NEW_COV = "Coverage: among the 33 applicable sub-items, Reported is 33 of 33 = 100.0%. Among all 34 sub-items, Reported is 33 of 34 = 97.1%. The v1 Partial item 1a is resolved in v2: Abstract Methods L15 now carries the cross-sectional design term and the two cross-sections wording (2014 and 2024). The remaining non-Reported item is 6b, which is not applicable because this is not a matched-participant design. This revision does not affect any numerical result, sample size or claim strength in the manuscript."
rep(OLD_COV, NEW_COV)

rep("- Structured abstract words L13-L19: 284 whitespace-delimited words across Purpose, Methods, Results and Conclusions, within the 300-word Springer limit recorded in the English v1 verification.",
    f"- Structured abstract words L13-L19: {meta['abstract_words']} whitespace-delimited words across Purpose, Methods, Results and Conclusions, within the 300-word Springer limit recorded in the English v2 verification.")

rep("- This checklist was generated against `Manuscript_en_v1_IAOEH.md` only and did not modify it or any Chinese v1-v3 file, Chinese STROBE checklist, Chinese numbers reconciliation, Chinese supplementary files, figures, stage 1 or stage 2 files, innovation assessment, target-journal recommendation, self-citation verification, repo, submission locks or submission ledger. Not submitted and not pushed to Feishu.",
    "- This checklist was generated against `Manuscript_en_v2_IAOEH.md` only and did not modify it or any Chinese v1-v3 file, Chinese STROBE checklist, Chinese numbers reconciliation, Chinese supplementary files, figures, stage 1 or stage 2 files, innovation assessment, target-journal recommendation, self-citation verification, repo, submission locks or submission ledger. Not submitted and not pushed to Feishu.")

rep("- Independent verification script: `_src/round013_material_agent/en_v1/verify_strobe_en_v1.py`, result written to `verify_strobe_en_v1.json`.",
    "- Independent verification script: `_src/round013_material_agent/en_v1/verify_strobe_en_v2.py`, result written to `verify_strobe_en_v2.json`.")

V2.write_text(new, encoding="utf-8", newline="\n")
raw = V2.read_bytes()
res = {
    "file": str(V2),
    "lines": len(new.splitlines()),
    "bytes": len(raw),
    "sha256": hashlib.sha256(raw).hexdigest(),
    "reported": 33,
    "partial": 0,
    "pending": 0,
    "na": 1,
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False))
