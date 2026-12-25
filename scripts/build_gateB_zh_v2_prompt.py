# -*- coding: utf-8 -*-
"""Build the Gate B re-review prompts (3 vendors, 3 roles) for the Chinese
submission manuscript v2 of round-013 candidate 2 (Eurostat ESAW hsw_ph3_09
material agent of contact mode, 2014 and 2024). Target journal: 安全与环境学报.
v2 is the revision answering the v1 Gate B P0 (2 items) and P1 (7 items);
re-review must confirm whether P0 is cleared, with at least one vendor new
relative to the v1 panel (DeepSeek, Zhipu GLM, Kimi)."""
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子"
MS = os.path.join(STAGE3, "Manuscript_zh_v2_安全与环境学报.md")
OUT_DIR = STAGE3

COMMON = """You are a peer reviewer conducting a Gate B RE-REVIEW (adversarial, independent) for 安全与环境学报 \
(Journal of Safety and Environment; Chinese core journal indexed in 北大核心, CSCD 核心库 and 中国科技核心; its official \
pages also list EI and Scopus; scope includes safety science and engineering, occupational safety and health, accident \
statistics, safety assessment methods, and environmental science). The manuscript below is the REVISED Chinese \
submission manuscript v2 prepared for 安全与环境学报 under its Guide for Authors: single-column Word, ~8,000 Chinese \
characters including tables/references/abstracts, title <=25 characters (here 22), Chinese abstract <=300 characters \
(here 296 word-like, 266 Chinese characters), English abstract >=300 words (here 345), 6 keywords with the first keyword \
a safety/environment discipline name (安全工程 / Safety engineering), GB/T 7714-2025 numbered references with bilingual \
entries for Chinese references (here 15 references including 3 journal self-citations [12]-[14] and the STROBE \
statement [15]). Be concrete, terse, and evidence-grounded; do not invent literature or numbers. Respond in English; \
quote short Chinese phrases from the manuscript where useful.

STUDY SUMMARY: A descriptive ecological analysis of the composition of 21 material-agent categories of contact mode in \
recorded occupational accidents across 31 European countries (31 in 2014; 30 in 2024, no UK), using Eurostat ESAW \
table hsw_ph3_09 (Accidents at work by sex, age, severity, NACE Rev. 2 activity and material agent of contact mode \
injury, DOI 10.2908/HSW_PH3_09, metadata updated 2026-10-21; data downloaded from the Eurostat API on 2026-12-26, \
2014-2024, 11 years, activity TOTAL, sex T, age TOTAL, unit NR counts). Two severities are analysed: D_GE4 (non-fatal \
accidents with 4 or more days of absence) and FAT (fatal accidents). Category shares use the sum of the 21 MAT \
categories (sum21) as denominator (Eq. 1); completeness C = sum21 / TOTAL; the table has no NSP or UNK category, so \
the unclassified residual appears as a completeness gap. A country-year is valid when TOTAL > 0, sum21 > 0 and all 21 \
MAT cells have values. Zero-value countries (TOTAL present but all 21 MAT = 0) are treated as not reporting the \
variable and are not treated as zero shares. Main sample: completeness >= 0.90 and no status flag; FAT main sample \
additionally requires TOTAL >= 20 cases. Paired countries within a year require both severities in the main sample in \
that year; cross-year paired countries require the same severity main sample in both 2014 and 2024. 2014 and 2024 have \
no status flags; intermediate years contain b flags (1,562 cells; 2020 has a 29-country break), so no trend anchors \
are drawn. Summary measures are cross-country medians, IQR (inclusive method) and contributing-country count n. \
Inference: within-country-year paired difference (FAT share minus D_GE4 share) with country bootstrap 95% CI (2,000 \
resamples, seed 20261226), signed-rank tests with tie-corrected normal approximation, plus exact sign test and \
20,000 sign-flip permutation test (supplementary Table S4); Benjamini-Hochberg q across the 21 categories is \
exploratory because shares and paired differences are constrained to sum to 100% / 0 (20-dimensional simplex). The \
2014-2024 within-country paired change is an exploratory secondary outcome. Sensitivity analyses: completeness \
thresholds 0.80/0.85/0.90/0.95; FAT count thresholds 0-50; official TOTAL denominator; EU27_2020 aggregate reference \
(completeness only 35.19%-56.15%, kept as incomplete reference). Key samples: 2014 D_GE4 main 16 countries, FAT main \
13; 2024 D_GE4 main 13, FAT main 10; within-country-year main pairs 11 (2014) and 8 (2024). Key 2024 results: \
D_GE4 top five MAT_0100 ground-level buildings/surfaces 28.00%, MAT_1400 materials/debris 17.80%, MAT_0200 \
above-ground buildings 8.42%, MAT_1100 conveying/transport/storage 8.38%, MAT_0600 non-powered hand tools 6.55% (top \
five 69.15%); FAT top five MAT_1200 land vehicles 23.08%, MAT_0100 15.25%, MAT_1400 9.37%, MAT_1800 humans/animals \
6.30%, MAT_1100 5.64% (top five 59.64%). Paired differences 2024 (8 pairs): MAT_1200 +15.98 pp (8/0 positive, \
p=0.0143, q=0.0363, bootstrap 95% CI 12.06 to 23.78), MAT_0100 -12.17 (1/7, q=0.0450), MAT_1400 -8.32 (0/8, \
q=0.0363), MAT_0600 -6.04 (0/8), MAT_0900 +4.29 (8/0), MAT_1100 -3.88, MAT_1000 -3.72, MAT_2000 +2.53, MAT_0700 \
-2.24, MAT_1500 +2.11, MAT_1700 -2.09, MAT_1300 +1.88 (q=0.0363 for all listed except MAT_0100 q=0.0450). 2014 (11 \
pairs) directions consistent: MAT_1200 +21.63 (11/0, q=0.0202), MAT_1400 -12.07, MAT_0100 -11.62, MAT_0600 -5.94, \
MAT_0900 +5.04; 19 of 21 categories share the same sign across the two years (MAT_0300 and MAT_1800 opposite). \
2014-2024 paired change: D_GE4 13 pairs, MAT_0100 +2.44 and MAT_1400 -2.17 point estimates, no category passes BH \
q<0.05; FAT 9 pairs none significant. All-valid pairs and FAT threshold 0 (11 pairs) give the same directions. With \
official TOTAL as denominator, 2024 main-sample median completeness is 95.61% (D_GE4) and 98.99% (FAT) and the top \
five lists are unchanged (maximum category share difference < 0.6 pp).

V2 MANUSCRIPT METADATA: 240 lines, 32,984 bytes, 20,244 characters (18,437 non-space), word-like 7,993 <= 8,000; \
Chinese abstract 296 word-like (266 Chinese characters) <= 300; English abstract 345 words >= 300; title 22 Chinese \
characters <= 25; 6 keywords; 15 references including 3 journal self-citations [12]-[14]; 3 main tables (Table 1 \
sample flow, Table 2 21-category median shares, Table 3 paired differences top 12 by 2024 absolute value), 3 main \
figures (completeness, 2024 composition, paired differences), supplementary Tables S1-S5 and Figure S1. Single author, \
School of Safety Engineering, China University of Mining and Technology. Declarations: ethics not applicable (public \
aggregate statistics); data and code availability statement includes the public repository link \
https://github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode (repository created with initial \
README; repository content sync is in progress); competing interests none; funding none; AI-use disclosure; STROBE \
checklist in supplement (v2: 33 Reported, 0 Partial, 0 Pending, 1 N/A item 6b). Gate evidence for v2: number \
traceability script 516 checks 0 failures; writing_check passed; gate_text FAIL 0 / WARN 0; writing-gate PASS (AI \
rate 50.5 low); paper_quality_gate PASS 100/100 (innovation 40/40, academic 30/30, quality 30/30; note this score \
uses the v1 Gate B record and this re-review is the remaining check); Gate A 10-page render visually inspected PASS; \
Gate C mechanical check PASS.

PRIOR GATE B v1 REVIEW AND REVISION CLAIMS (verify these independently; do NOT assume they are fixed):
- v1 P0-1: Chinese abstract listed only four of the five leading 2024 D_GE4 categories, omitting conveying, transport \
and storage systems (MAT_1100, 8.38%), inconsistent with text, English abstract and Table 2. Claimed v2 fix: the \
Chinese abstract now lists all five leading categories (MAT_0100 28.00%, MAT_1400 17.80%, MAT_0200 8.42%, MAT_1100 \
8.38%, MAT_0600 6.55%, total 69.15%).
- v1 P0-2: wording "stable" across Chinese abstract, English abstract, discussion and conclusion exceeded the evidence \
(two cross-sections with different country sets, no category passing BH q<0.05 for 2014-2024 change). Claimed v2 \
fix: replaced by "directionally consistent across the two cross-sections", stating main-sample complete-decomposition \
countries, incomplete overlap of country sets, no category passing BH correction for change, no trend inference, and \
no extrapolation to Europe as a whole.
- v1 P1 items (7): (1) small-sample inference and exact sign/permutation tests surfaced; (2) compositional constraint \
(shares sum to 100%, 20-dimensional simplex, BH q exploratory) explained in Methods and Limitations; (3) rationale for \
sum21 denominator vs official TOTAL added in 2.1; (4) over-extrapolation to Europe restricted in abstracts, \
discussion, limitations and conclusion; (5) explanatory sentence on fall/being hit/crush removed or reframed as \
interpretive inference and stated that the table does not code contact mode or injury type; (6) public repository link \
added to the data and code availability statement; (7) concrete operational examples for Chinese statistical practice \
added to the Discussion.

INSTRUCTIONS (re-review):
1. Answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g., a plain table of national material-agent \
shares by severity and year, or the existing Eurostat published tables / Statistics Explained products), and does the \
main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (especially any causal, policy, "first", "stable", or \
"prevention priority" claim)?
   4. Would 安全与环境学报 send it for review / accept its scope, and what would reviewers demand? Consider that the \
journal is a Chinese safety and environment journal and the manuscript is a European multi-country ecological \
description of material-agent composition with no China data, only three journal self-citations and a discussion \
linking to Chinese accident studies.
2. EXPLICITLY verify the two prior P0 items one by one: state whether P0-1 and P0-2 are CLEARED or NOT CLEARED based \
on the v2 text you read, quoting the exact Chinese phrases/numbers you relied on. Also check whether the revision \
introduced any new inconsistency, new overclaim, or fact error.
3. List problems as P0 (must fix before submission; fatal to credibility or journal acceptance), P1 (should fix; \
material weakness), P2 (optional improvement), each item tight and concrete. If there is no P0, say "No P0" \
explicitly and list only P1/P2 or state none.
4. Check the manuscript against its own reported evidence: abstract numbers vs text vs Tables 1-3 (Chinese and \
English abstracts must agree with each other and with the text/tables); sample sizes and exclusion rules 2014 vs \
2024; wording of conclusions vs the reported statistics; denominator choice (sum21 vs official TOTAL); zero-value \
country treatment; multiple testing; small-sample inference; compositional constraint; representativeness given large \
countries excluded (DE, FR, IT, NL, SE, DK, NO); whether cited evidence is used accurately; whether the Chinese \
journal fit is adequate; word-like length and journal limits.
5. Do NOT invent literature or numbers. Quote short Chinese phrases where useful.
6. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), and the top 3 \
concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 1400 words. Required structure:
## Answers to four gate questions
## Prior P0 verification
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes

--- MANUSCRIPT (Chinese submission manuscript v2, 安全与环境学报) ---
"""

ROLE_HEAD = {
    "qwen": """ROLE ASSIGNMENT: You are the VERIFICATION reviewer from a NEW vendor not present in the v1 panel. \
Your primary job is to audit internal coherence of the revised manuscript v2: check Chinese and English abstract \
numbers against each other, against the text and Tables 1-3; sample counts and exclusion rules across 2014 and 2024; \
denominator and completeness arithmetic; wording of conclusions against the statistics; reference numbering and \
self-citations; and whether the STROBE/declaration requirements are met. Report any mismatch you can verify from \
the text; do not invent numbers. Be strict about whether the two prior P0 items are genuinely fixed.\n\n""",
    "deepseek": """ROLE ASSIGNMENT: You are the ADVERSARIAL reviewer (same adversarial role as in the v1 review). Your \
primary job is to attack the REVISED manuscript v2: test whether the two prior P0 items are genuinely cleared or only \
cosmetically patched, try to refute its main claim, question the data and definitions, identify residual fatal flaws \
and overclaims, and decide whether it now deserves publication in 安全与环境学报. Be skeptical but fair; every \
objection must cite the manuscript text or numbers.\n\n""",
    "kimi": """ROLE ASSIGNMENT: You are the INDEPENDENT third-vendor reviewer (same role as in the v1 review). Give a \
fresh, balanced reassessment of the revised manuscript v2 after revision: whether the prior P0/P1 concerns are \
properly addressed, whether the main comparison (country-year composition and within-country-year fatal-minus-nonfatal \
paired difference) is a genuine, non-trivial addition over Eurostat published tables, and whether the study now meets \
the journal's scope and quality expectations.\n\n""",
}


def build():
    ms = open(MS, encoding="utf-8").read()
    for role, head in ROLE_HEAD.items():
        prompt = head + COMMON + ms
        out = os.path.join(OUT_DIR, "gateB_zh_v2_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8").write(prompt)
        print(role, "prompt chars", len(prompt), "->", out)
    print("manuscript chars", len(ms))


if __name__ == "__main__":
    build()
