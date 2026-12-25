# eurostat-esaw-material-agent-contact-mode

Composition and severity gradient of material agents of contact mode in European occupational accidents, based on the Eurostat ESAW table hsw_ph3_09 (DOI: 10.2908/HSW_PH3_09), cross-sections 2014 and 2024.

- Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China (ORCID 0009-0002-9609-2968).
- Target journal: Journal of Safety and Environment (安全与环境学报).
- Status: submission package v3 complete. Quality gates passed (paper_quality_gate 100/100, gate A page-by-page inspection PASS, gate B three-vendor adversarial review P0 cleared, gate C mechanical check PASS).

## Repository contents

| Path | Content |
|---|---|
| `manuscript/` | Chinese submission manuscript v3 in Markdown (240 lines, 7,985 word-like), single-column Word submission layout and 10-page PDF, STROBE checklist v3 |
| `supplementary/` | Supplementary tables S1 to S5 (completeness by country, annual series and flags, threshold and denominator sensitivity, all valid pairs, STROBE checklist), Supplementary Figure S1 (PNG, 600 dpi), source CSV, bilingual caption and manifest |
| `figures/` | Main figures 1 to 3 and Supplementary Figure S1 (PNG, 600 dpi) with source CSVs and `figure_sources.json` |
| `data/` | Derived aggregate tables from the public ESAW table: country-year panel, composition, paired difference and change tables, `results_stage2.json`, analysis plan, data dictionary and results summary |
| `scripts/` | Stage 1 data check, Stage 2 build and results scripts, figure scripts, manuscript build scripts (v2 to v3), number traceability check, STROBE and supplementary build and verification scripts, layout build and verification scripts, gate B prompt builder and vendor runner, gate C runner, self-citation DOI check |
| `docs/` | Innovation assessment, journal selection and scope alignment, journal self-citation verification, number traceability record, adversarial review records, gate A and gate C records, revision and layout records, supplementary records, quality gate report |

Print-ready 600 dpi TIFF copies of the figures and of Supplementary Figure S1 are kept in the submission package and omitted here to keep the repository small. The PNG files carry the same 600 dpi content.

## Data source

Eurostat table hsw_ph3_09 (accidents at work by sex, age, severity, contact mode and material agent), DOI: 10.2908/HSW_PH3_09. The downloaded JSON files are not redistributed here. All files under `data/` are derived aggregate tables and results computed from the public table. No individual-level or micro data are included.

## Key data rules

- Category shares use the sum of the 21 material-agent categories as denominator (sum21). The official TOTAL column, which includes an unclassified residual, is used as a sensitivity comparison.
- A country-year enters the main sample when the decomposition completeness (sum21 / TOTAL) is at least 0.90 and the row has no status flag. Fatal accidents additionally require at least 20 cases.
- Zero-reporting country-years are recorded as zero with an explicit indicator; the 2024 data do not include the United Kingdom.
- Within-country-year paired differences (fatal minus non-fatal shares, D_GE4) use a country bootstrap of 2,000 resamples, Wilcoxon signed-rank tests, exact sign tests and a 20,000-resample sign-flip permutation test, with Benjamini-Hochberg correction across the 21 categories.

## Reproducibility note

The scripts were run in the author's local pipeline. They use absolute paths rooted at the local project directory, and read inputs from the Stage 1 and Stage 2 directories; corresponding files are collected here under `data/`, `figures/` and `manuscript/`. The reported tables, figures and numbers match `data/results_stage2.json` and `data/matagent_panel.csv` cell by cell, as documented in `docs/数字对账_zh_v3.md` and `docs/门C_机械检查记录_zh_v3.md`.
