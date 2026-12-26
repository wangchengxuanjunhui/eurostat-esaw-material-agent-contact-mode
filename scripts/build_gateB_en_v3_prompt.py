# -*- coding: utf-8 -*-
"""Build the Gate B v3 re-review prompts (4 vendors: DeepSeek adversarial, Kimi
independent, Zhipu verification, ByteDance Seed new-vendor independent) for the
English submission manuscript v3 of round-013 candidate 2 (Eurostat ESAW
hsw_ph3_09 material agents of contact mode, 2014 and 2024), target journal
International Archives of Occupational and Environmental Health (IAOEH, Springer,
Original Article)."""
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子"
MS = os.path.join(STAGE3, "Manuscript_en_v3_IAOEH.md")
OUT_DIR = STAGE3

COMMON = """You are a peer reviewer conducting a Gate B RE-REVIEW for the International Archives of Occupational and \
Environmental Health (IAOEH; Springer; SCIE; ISSN 0340-0131 / 1432-1246; Original Article track). \
IAOEH states in its Aims & Scope that it welcomes Original Articles, Review Articles, Commentaries, and Letters to the \
Editor that focus on exposures or health outcomes associated with the occupational or ambient environment. Springer \
expects Original Articles to follow the ICMJE Uniform Requirements, with a structured abstract, keywords, \
declarations, numbered references and a STROBE checklist for observational studies. Be concrete, terse and \
evidence-grounded; do not invent literature, references or numbers. Respond in English and quote short phrases from the \
manuscript where useful.

WHAT THIS ROUND IS: This is the re-review of English manuscript v3 after the first English Gate B review (on v2) \
raised P1/P2 items. Your job is to verify item by item whether the agreed revisions were actually made in v3, check \
whether the revisions introduced any new inconsistency, number error, overclaim or reference problem, and state \
explicitly whether any P0 remains. Do NOT assume the revisions are correct or complete: verify them against the v3 \
text you read. You were NOT told the modifications are sufficient.

STUDY SUMMARY: A descriptive ecological analysis of the composition of 21 material-agent categories of the contact mode \
in recorded occupational accidents across European countries, using Eurostat ESAW table hsw_ph3_09 (Accidents at work by \
sex, age, severity, NACE Rev. 2 activity and material agent of contact mode injury; DOI 10.2908/HSW_PH3_09; metadata \
updated 2026-10-21; data retrieved from the Eurostat API on 2026-12-26; 31 countries in 2014 to 2024, 11 years; \
activity TOTAL, sex T, age TOTAL, unit NR counts). Two severities are analysed: D_GE4 (non-fatal accidents with four \
or more days of absence) and FAT (fatal accidents). Category shares use the sum of the 21 MAT categories (sum21) as \
denominator; completeness C = sum21 / TOTAL; the table has no NSP or UNK category, so the unclassified residual appears \
as a completeness gap. A country-year is valid when TOTAL > 0, sum21 > 0 and all 21 MAT cells have values. \
Zero-reporting country-years (TOTAL present while all 21 MAT cells are 0) are treated as non-reported, not as zero \
shares. Main sample: completeness >= 0.90 and no status flag; the FAT main sample additionally requires TOTAL >= 20 \
cases. Within-country-year pairing requires both severities in the main sample in the same year; cross-year pairing \
requires the same severity main sample in both 2014 and 2024. Both severities had no status flag in all 31 countries \
in 2014 and 30 countries in 2024 (UK missing in 2024); intermediate years contain 1,562 b-flagged cells and 2020 had \
breaks in 29 countries, so no trend anchors are drawn. Summary measures are cross-country medians, IQR (inclusive \
method) and contributing-country count n. Inference: within-country-year paired difference (FAT share minus D_GE4 \
share) with country-level bootstrap 95% CI (2,000 resamples, seed 20261226), Wilcoxon signed-rank test (tie-corrected \
normal approximation), exact sign test and 20,000 sign-flip permutation test (Supplementary Table S4); Benjamini-Hochberg \
q across the 21 categories is exploratory because shares and paired differences are constrained to sum to 100% / 0 \
(20-dimensional simplex). Same-country 2014-2024 paired change is an exploratory secondary outcome. Sensitivity \
analyses: completeness thresholds 0.80/0.85/0.90/0.95; FAT count thresholds 0-50; official TOTAL denominator; EU27_2020 \
aggregate reference (completeness only 35.19%-56.15%, kept as incomplete reference). Key samples: 2014 D_GE4 main 16 \
countries, FAT main 13; 2024 D_GE4 main 13, FAT main 10; within-country-year main pairs 11 (2014) and 8 (2024). Key \
2024 results: D_GE4 top five MAT_0100 ground-level buildings/surfaces 28.00%, MAT_1400 materials/debris 17.80%, \
MAT_0200 above-ground buildings 8.42%, MAT_1100 conveying/transport/storage 8.38%, MAT_0600 non-powered hand tools \
6.55% (top five 69.15%); FAT top five MAT_1200 land vehicles 23.08%, MAT_0100 15.25%, MAT_1400 9.37%, MAT_1800 \
humans/animals 6.30%, MAT_1100 5.64% (top five 59.64%). Paired differences 2024 (8 pairs): MAT_1200 +15.98 pp (8/0 \
positive, p=0.0143, q=0.0363, bootstrap 95% interval 12.06 to 23.78), MAT_0100 -12.17 (1/7, q=0.0450), MAT_1400 -8.32 \
(0/8, q=0.0363), MAT_0600 -6.04 (0/8), MAT_0900 +4.29 (8/0), MAT_1100 -3.88, MAT_1000 -3.72, MAT_2000 +2.53, MAT_0700 \
-2.24, MAT_1500 +2.11, MAT_1700 -2.09, MAT_1300 +1.88. 2014 (11 pairs) directions consistent: MAT_1200 +21.63 (11/0), \
MAT_1400 -12.07, MAT_0100 -11.62, MAT_0600 -5.94, MAT_0900 +5.04; 19 of 21 categories share the same sign across the \
two years (MAT_0300 and MAT_1800 opposite). All-valid pairs and FAT count threshold 0 (11 pairs) give the same \
directions. Official TOTAL denominator: 2024 main-sample median completeness 95.61% (D_GE4) and 98.99% (FAT), top five \
unchanged (maximum difference < 0.6 pp).

MANUSCRIPT v3 METADATA: 218 lines, 40,150 characters, 33,825 non-space characters, 40,334 bytes; structured Abstract \
296 words (limit 300); 6 keywords; 14 references, including 3 IAOEH self-citations ([9] Heimonen et al 2023; [12] Moon \
2022; [13] Benkhalifa 2026) plus official data sources; 3 tables (Table 1 sample flow and completeness; Table 2 \
21-category median shares for 2014 and 2024; Table 3 within-country-year paired differences, top 12 by 2024 absolute \
value), 3 figures (Fig. 1 completeness by country; Fig. 2 2024 composition; Fig. 3 paired differences), Supplementary \
Tables S1-S4, Supplementary Figure S1 and Supplementary Material S5 (STROBE checklist). Single author, School of \
Safety Engineering, China University of Mining and Technology. Declarations: ethics not applicable (public aggregate \
statistics); data and code availability statement includes the public repository link \
https://github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode; competing interests none; funding \
none; AI-use disclosure; STROBE checklist in supplement (Reported 33, Partial 0, Pending 0, N/A 1 item 6b).

V3 CHANGES RELATIVE TO V2 (exactly 15 lines changed; all other 203 lines byte-identical; no numbers, tables, figures \
or references were altered except the two reference-marker/note items below):
- L3 Title narrowed: adds 'in reporting-complete European countries, 2014 and 2024' (was '... European occupational \
accidents').
- L13 Abstract Purpose: 'in Europe' -> 'in reporting-complete European countries'.
- L15 Abstract Methods: retains 'descriptive cross-sectional comparison' and 'two cross-sections (2014 and 2024)'.
- L17 Abstract Results: adds 'non-powered hand tools (-6.04, 0 of 8 positive)' next to MAT_0900; adds 'exploratory \
q = 0.0363 unless stated'; uses full name 'portable or mobile machines and equipment'.
- L19 Abstract Conclusions: full name 'portable or mobile machines and equipment'.
- L47 Methods 2.2: adds sentence that a zero-reporting country-year has sum21 0, fails the validity rule, and is \
excluded from all shares.
- L65 Results 3.2: rewrites the last sentence to remove the repeated phrase about hand tools with power source \
unspecified.
- L71 Results 3.3: adds sentence that exact sign test and sign-flip permutation test are directionally consistent \
with the Wilcoxon approximation for four leading 2024 categories (8 of 8 same sign; exact sign p = 0.0078; \
permutation p = 0.0075; Supplementary Table S4 section S4E).
- L79 Results 3.4: adds direct main-sample vs all-valid baseline comparison for 2024 D_GE4 (28.00% vs 26.44% \
ground-level buildings and surfaces; 17.80% vs 17.00% materials and debris).
- L93 Discussion limitations: adds sentence that the eight 2024 paired countries (AT, BG, CZ, ES, HU, LV, PL, RO) \
are concentrated in Central and Eastern Europe and their recording and coding systems may be more similar to one \
another than to those of the excluded countries.
- L97 Conclusion first sentence narrowed to 'Based on Eurostat ESAW table hsw_ph3_09, among reporting-complete \
European countries the listed material agents of the contact mode showed directionally consistent severity gradients \
in 2014 and 2024.'
- L133 Reference [13] Benkhalifa 2026: adds 'Advance online publication' marker.
- L154 Table 1 note: adds 'Median completeness and range are among valid country-years (zero-reporting countries \
excluded).'
- L201 Table 3 note: 'p is the two-sided Wilcoxon signed-rank test (tie-corrected normal approximation)'.
(Line L1 is the version header line.)

PRIOR GATE B v2 PROBLEMS AND RULINGS TO VERIFY (each must be checked against the v3 text; quote the v3 line):
1. P1-1: Table 3 note said only 'two-sided Wilcoxon test' while Methods 2.3 said tie-corrected normal approximation; \
also exact sign test / permutation test p-values appeared only in Supplementary Table S4. Ruling: v3 Table 3 note \
changed and Results 3.3 adds the exact/permutation test sentence.
2. P1-2: title/abstract/conclusion overclaimed geographic scope ('European occupational accidents', 'in Europe', \
'21 categories showed a consistent composition and severity gradient'). Ruling: v3 narrows title, Abstract Purpose and \
Conclusion first sentence to reporting-complete countries / listed categories. Check that the abstract and title are \
now consistent with the 8-13 country evidence.
3. P1-3: Abstract selectively reported MAT_0900 (+4.29) while omitting MAT_0600 (-6.04, 0 of 8 positive). Ruling: v3 \
adds MAT_0600 to the Abstract Results.
4. P1-4: Abstract listed BH q without labelling it exploratory; abstract used 'mobile machines' rather than the full \
category name. Ruling: v3 adds 'exploratory' and the full name 'portable or mobile machines and equipment', keeping \
the Abstract within 300 words.
5. P1-5: representativeness / regional concentration / recording-system differences were not discussed. Ruling: v3 L93 \
adds the Central-Eastern-Europe recording/coding similarity limitation.
6. P1-6: zero-reporting country handling and validity definition. Ruling: v3 L47 adds the explicit sentence that \
zero-reporting country-years fail the validity rule because sum21 is 0 and are excluded from all shares.
7. P1-7: reference [13] Benkhalifa 2026 marker. Ruling: v3 L133 adds 'Advance online publication'. (No number changed.)
8. P1-8: proposal to change STROBE 6b from N/A to Reported. Ruling: NOT adopted, because 6b applies to matched \
studies only and this is not a matched design; STROBE summary stays Reported 33, Partial 0, Pending 0, N/A 1.
9. P1-9: direct side-by-side comparison with the official/all-valid Eurostat baseline. Ruling: v3 L79 adds the \
2024 D_GE4 main-sample vs all-valid comparison (28.00% vs 26.44%; 17.80% vs 17.00%).
10. P2-10: repeated phrase in Results 3.2 last sentence. Ruling: v3 L65 rewrites it.
11. P2-11: Table 1 note did not say whether median completeness includes zero-reporting countries. Ruling: v3 L154 adds \
the clarification.
12. P2-14: Abstract used 'mobile machines' instead of full name. Ruling: merged into P1-4.
13. P2-13: public repository sync (not a manuscript text item; check whether the Data availability statement link is \
present and consistent, but do not penalize for repository state you cannot inspect).
14. P2-15/P2-16: country lists already in Supplementary Table S1C; more detailed limitation discussion merged into \
P1-4/P1-5.

INSTRUCTIONS:
1. Verify each prior item (1-14 above) as RESOLVED / PARTIAL / NOT RESOLVED, with the v3 line anchor and short quote. \
If a claimed change is missing, incorrect, or introduces a new inconsistency, say so explicitly.
2. Check the v3 text as a whole for any residual P0 (must fix before submission; fatal to credibility or journal \
acceptance), and list any new P1 (should fix; material weakness) or P2 (optional). If none, say 'No P0' explicitly. \
Pay specific attention to: abstract numbers vs text vs Tables 1-3; the abstract word count claim; the 300-word limit; \
the sign of MAT_0600 and MAT_0900 statements; whether adding MAT_0600 to the abstract is accurate; whether narrowing \
the title/abstract/conclusion created any inconsistency elsewhere (e.g., Discussion); reference numbering and \
citation first-appearance order; the 3 IAOEH self-citations; STROBE/declaration completeness.
3. Answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (existing Eurostat published tables / Statistics \
Explained products, or a plain table of national material-agent shares by severity and year), and does the main \
analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (especially any causal, policy, 'first', 'stable', 'trend', \
or 'prevention priority' claim)?
   4. Would IAOEH send it for review / accept its scope now, and what would reviewers still demand?
4. Do NOT invent literature or numbers. Quote short phrases from the manuscript where useful.
5. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), P0 status \
(No P0 / list P0), and whether this v3 is ready to submit after any remaining fixes.

Keep the whole answer under 1500 words. Required structure:
## Prior issues verification (item by item)
## Problems (P0 / P1 / P2)
## Answers to four gate questions
## Verdict (with P0 status and readiness)
## Top 3 fixes (or state none)

--- MANUSCRIPT (English submission manuscript v3, IAOEH Original Article) ---
"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the ADVERSARIAL re-reviewer. Your primary job is to attack this English \
manuscript v3: verify each claimed fix skeptically, try to refute its main claim, question the data and definitions, \
and identify any residual fatal flaw, overclaim or newly introduced inconsistency. Be skeptical but fair; every \
objection must cite the manuscript text or numbers.\n\n""",
    "kimi": """ROLE ASSIGNMENT: You are the INDEPENDENT third-vendor re-reviewer. Give a fresh, balanced assessment of \
the English manuscript v3 without assuming the revisions are adequate: verify each prior issue, judge whether the \
main comparison is a genuine addition over Eurostat published tables, whether the conclusions match the evidence, \
and whether the study meets IAOEH scope and quality expectations.\n\n""",
    "zhipu": """ROLE ASSIGNMENT: You are the VERIFICATION re-reviewer. Audit internal coherence of the English manuscript \
v3: check abstract numbers against the text and Tables 1-3; sample counts and exclusion rules across 2014 and 2024; \
denominator and completeness arithmetic; the claimed abstract word count; the sign and values of the MAT_0600 and \
MAT_0900 statements; wording of conclusions against the statistics; reference numbering, citation first-appearance \
order and the three IAOEH self-citations; and whether STROBE and declaration requirements are met. Report any \
mismatch you can verify from the text; do not invent numbers. Be strict about whether any residual P0 remains.\n\n""",
    "seed": """ROLE ASSIGNMENT: You are the NEW-VENDOR independent re-reviewer (you did not take part in the previous \
English v2 review). Give a completely fresh assessment of the English manuscript v3: verify each prior issue against \
the text, check internal consistency and external plausibility of the described analysis, judge whether the study fits \
IAOEH scope and whether the conclusions are supported, and state whether any P0 remains.\n\n""",
}


def build():
    ms = open(MS, encoding="utf-8").read()
    for role, head in ROLE_HEAD.items():
        prompt = head + COMMON + ms
        out = os.path.join(OUT_DIR, "gateB_en_v3_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8", newline="\n").write(prompt)
        print(role, "prompt chars", len(prompt), "->", out)
    print("manuscript chars", len(ms))


if __name__ == "__main__":
    build()
