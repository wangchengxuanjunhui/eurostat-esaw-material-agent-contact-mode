# -*- coding: utf-8 -*-
"""Build the Gate B adversarial-review prompts (3 vendors, 3 roles) for the
English submission manuscript v2 of round-013 candidate 2 (Eurostat ESAW
hsw_ph3_09 material agents of contact mode, 2014 and 2024), target journal
International Archives of Occupational and Environmental Health (IAOEH, Springer,
Original Article). Three different vendors: DeepSeek (adversarial), Kimi (Moonshot,
independent third vendor), Qwen (Alibaba, verification reviewer)."""
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子"
MS = os.path.join(STAGE3, "Manuscript_en_v2_IAOEH.md")
OUT_DIR = STAGE3

COMMON = """You are a peer reviewer conducting a Gate B INDEPENDENT ADVERSARIAL REVIEW for the International Archives of \
Occupational and Environmental Health (IAOEH; Springer; SCIE; ISSN 0340-0131 / 1432-1246; Original Article track). \
IAOEH states in its Aims & Scope that it welcomes Original Articles, Review Articles, Commentaries, and Letters to the \
Editor that focus on exposures or health outcomes associated with the occupational or ambient environment. Springer \
expects Original Articles to follow the ICMJE Uniform Requirements, with a structured abstract, keywords, \
declarations, numbered references and a STROBE checklist for observational studies. Be concrete, terse and \
evidence-grounded; do not invent literature, references or numbers. Respond in English and quote short phrases from the \
manuscript where useful.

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

MANUSCRIPT v2 METADATA: 218 lines, 38,901 characters, 32,751 non-space characters; structured Abstract 295 words \
(limit 300); 6 keywords; 14 references, including 3 IAOEH self-citations ([9] Heimonen et al 2023; [12] Moon 2022; \
[13] Benkhalifa 2026) plus official data sources; 3 tables (Table 1 sample flow and completeness; Table 2 \
21-category median shares for 2014 and 2024; Table 3 within-country-year paired differences, top 12 by 2024 absolute \
value), 3 figures (Fig. 1 completeness by country; Fig. 2 2024 composition; Fig. 3 paired differences), Supplementary \
Tables S1-S4, Supplementary Figure S1 and Supplementary Material S5 (STROBE checklist). Single author, School of \
Safety Engineering, China University of Mining and Technology. Declarations: ethics not applicable (public aggregate \
statistics); data and code availability statement includes the public repository link \
https://github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode; competing interests none; funding \
none; AI-use disclosure; STROBE checklist in supplement (Reported 33, Partial 0, Pending 0, N/A 1 item 6b).

LINEAGE AND PRIOR GATE B RECORD: this English manuscript v2 is the IAOEH submission version derived from a Chinese \
manuscript that went through Gate B twice. Chinese v1 Gate B (three vendors) raised two P0: (1) the Chinese abstract \
omitted one of the five leading 2024 D_GE4 categories; (2) wording 'stable' overclaimed cross-year consistency. \
Chinese v2 fixed both and a three-vendor re-review declared both P0 cleared; Chinese v3 fixed remaining P1 wording \
(2014 has 31 countries vs 2024 has 30; the table does contain strata by sex, age and activity but the analysis uses \
TOTAL aggregates only; direction-consistency wording narrowed to the listed categories). English v1 changed the \
target journal to IAOEH and rewrote the text in English; English v2 added the design terms 'descriptive cross-sectional \
comparison' and 'two cross-sections (2014 and 2024)' to the Abstract Methods to make STROBE item 1a Reported. \
Do NOT assume these fixes are correct: verify the English v2 text you read on its own terms, and check whether the \
English rewriting introduced any new inconsistency, overclaim or fact error.

INSTRUCTIONS:
1. Answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g., the existing Eurostat published tables /
      Statistics Explained products, or a plain table of national material-agent shares by severity and year), and does
      the main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (especially any causal, policy, 'first', 'stable', 'trend',
      or 'prevention priority' claim)?
   4. Would IAOEH send it for review / accept its scope, and what would reviewers demand? Consider that IAOEH focuses on
      exposures or health outcomes associated with the occupational or ambient environment and that the manuscript is a
      descriptive ecological composition of recorded accidents without individual exposure or health-outcome data.
2. List problems as P0 (must fix before submission; fatal to credibility or journal acceptance), P1 (should fix;
   material weakness), P2 (optional improvement), each item tight and concrete. If there is no P0, say 'No P0'
   explicitly and list only P1/P2 or state none.
3. Check the manuscript against its own reported evidence: abstract numbers vs text vs Tables 1-3; sample sizes and
   exclusion rules 2014 vs 2024; wording of conclusions vs the reported statistics; denominator choice (sum21 vs
   official TOTAL); zero-reporting-country treatment; multiple testing; small-sample inference; compositional
   constraint; representativeness given large countries excluded (DE, FR, IT, NL, SE, DK, NO); whether cited evidence is
   used accurately (including the three IAOEH self-citations); whether the IAOEH fit is adequate; reference numbering
   and citation first-appearance order; STROBE/declaration completeness.
4. Do NOT invent literature or numbers. Quote short phrases from the manuscript where useful.
5. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), and the top 3
   concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 1500 words. Required structure:
## Answers to four gate questions
## Prior issues and consistency check
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes

--- MANUSCRIPT (English submission manuscript v2, IAOEH Original Article) ---
"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the ADVERSARIAL reviewer. Your primary job is to attack this English \
manuscript v2: try to refute its main claim, question the data and definitions, identify residual fatal flaws and \
overclaims, and decide whether it deserves publication in IAOEH. Be skeptical but fair; every objection must cite the \
manuscript text or numbers.\n\n""",
    "kimi": """ROLE ASSIGNMENT: You are the INDEPENDENT third-vendor reviewer. Give a fresh, balanced assessment of the \
English manuscript v2: whether the main comparison (country-year composition and within-country-year \
fatal-minus-nonfatal paired difference) is a genuine, non-trivial addition over Eurostat published tables, whether the \
conclusions match the evidence, and whether the study meets IAOEH scope and quality expectations.\n\n""",
    "qwen": """ROLE ASSIGNMENT: You are the VERIFICATION reviewer. Your primary job is to audit internal coherence of the \
English manuscript v2: check abstract numbers against the text and Tables 1-3; sample counts and exclusion rules \
across 2014 and 2024; denominator and completeness arithmetic; wording of conclusions against the statistics; \
reference numbering, citation first-appearance order and the three IAOEH self-citations; and whether STROBE and \
declaration requirements are met. Report any mismatch you can verify from the text; do not invent numbers. Be strict \
about whether any residual P0 remains.\n\n""",
}


def build():
    ms = open(MS, encoding="utf-8").read()
    for role, head in ROLE_HEAD.items():
        prompt = head + COMMON + ms
        out = os.path.join(OUT_DIR, "gateB_en_v2_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8").write(prompt)
        print(role, "prompt chars", len(prompt), "->", out)
    print("manuscript chars", len(ms))


if __name__ == "__main__":
    build()
