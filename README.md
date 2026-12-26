# eurostat-esaw-material-agent-contact-mode

Composition and severity gradient of material agents of contact mode in European occupational accidents, based on the Eurostat ESAW table hsw_ph3_09 (DOI: 10.2908/HSW_PH3_09), cross-sections 2014 and 2024.

- Repository: https://github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode
- Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China (ORCID 0009-0002-9609-2968).
- Current target journal: International Archives of Occupational and Environmental Health (IAOEH), Springer, Original Article.
- Current manuscript: `manuscript/Manuscript_en_v4_IAOEH.md` (English, 2026-12-27).
- Status: English v4 manuscript, English figures and English supplementary materials prepared. Deterministic gates passed (writing_check, gate_text, writing-gate, paper_quality_gate 100/100). Gate B on English v3 was reviewed independently by four vendors and reported no P0, and the residual P2 wording items were implemented in v4. Gate A page-by-page inspection, Gate C mechanical check and IAOEH submission layout are still pending. The manuscript has not been submitted.
- Earlier Chinese submission package v3, prepared for Journal of Safety and Environment, is retained unchanged for traceability. It was not submitted because that journal already had another manuscript under review.

## Repository contents

| Path | Content |
|---|---|
| `manuscript/` | English v3 and v4 IAOEH manuscripts, STROBE checklists v3 and v4, plus the archived Chinese submission manuscript v3 (Markdown, Word layout and PDF) |
| `supplementary/` | Chinese supplementary tables S1 to S5, Supplementary Figure S1 (PNG, 600 dpi), source CSV, caption and manifest |
| `figures/` | Chinese main figures 1 to 3 and Supplementary Figure S1 (PNG, 600 dpi) with source CSVs and `figure_sources.json` |
| `supplementary_en/` | English supplementary tables S1 to S5, Supplementary Figure S1 (PNG, 600 dpi), source CSV, caption and manifest |
| `figures_en/` | English main figures 1 to 3 and Supplementary Figure S1 (PNG, 600 dpi) with source CSVs, English captions and `figure_sources.json` |
| `data/` | Derived aggregate tables from the public ESAW table: country-year panel, composition, paired difference and change tables, `results_stage2.json`, analysis plan, data dictionary and results summary |
| `scripts/` | Chinese and English analysis, figure, manuscript, STROBE, supplementary, number-traceability and review scripts |
| `docs/` | Innovation assessment, journal selection and scope alignment, journal self-citation verification, number traceability, adversarial review records, gate records, revision and layout records, supplementary records, quality gate report |

Print-ready 600 dpi TIFF copies of the figures and of Supplementary Figure S1 are kept in the submission package and omitted here to keep the repository small. The PNG files carry the same 600 dpi content.

## Data source

Eurostat table hsw_ph3_09 (accidents at work by sex, age, severity, contact mode and material agent), DOI: 10.2908/HSW_PH3_09. The downloaded JSON files are not redistributed here. All files under `data/` are derived aggregate tables and results computed from the public table. No individual-level or micro data are included.

## Key data rules

- Category shares use the sum of the 21 material-agent categories as denominator (sum21). The official TOTAL column, which includes an unclassified residual, is used as a sensitivity comparison.
- A country-year enters the main sample when the decomposition completeness (sum21 / TOTAL) is at least 0.90 and the row has no status flag. Fatal accidents additionally require at least 20 cases.
- Zero-reporting country-years are recorded as zero with an explicit indicator; the 2024 data do not include the United Kingdom.
- Within-country-year paired differences (fatal minus non-fatal shares, D_GE4) use a country bootstrap of 2,000 resamples, Wilcoxon signed-rank tests, exact sign tests and a 20,000-resample sign-flip permutation test, with Benjamini-Hochberg correction across the 21 categories.

## Reproducibility note

The scripts were run in the author's local pipeline. They use absolute paths rooted at the local project directory, and read inputs from the Stage 1 and Stage 2 directories. Corresponding files are collected here under `data/`, `figures_en/`, `supplementary_en/` and `manuscript/`. The reported tables, figures and numbers match `data/results_stage2.json` and `data/matagent_panel.csv` cell by cell, as documented in `docs/数字对账_zh_v3.md`, `docs/英文投稿稿_v4_修订与核验记录.md` and `docs/门C_机械检查记录_zh_v3.md`.
