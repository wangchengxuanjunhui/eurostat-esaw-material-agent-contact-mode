> 英文投稿稿 v4（拟投 International Archives of Occupational and Environmental Health，Springer，Original Article）

# Material agents of the contact mode in occupational accidents: cross-country composition of 21 categories and within-country-year fatal-to-non-fatal severity gradients in reporting-complete European countries, 2014 and 2024

**Author:** Chengxuan Wang

**Affiliation:** School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Corresponding author:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. E-mail: 16263597@cumt.edu.cn. ORCID: 0009-0002-9609-2968

## Abstract

**Purpose:** The material agent of the contact mode is the physical object involved in accidents, yet cross-country evidence on its composition by severity is limited. This study compares 21 material-agent categories and fatal-to-non-fatal severity gradients in reporting-complete European countries in 2014 and 2024.

**Methods:** This descriptive cross-sectional comparison used two cross-sections (2014 and 2024) and Eurostat ESAW table hsw_ph3_09 (DOI: 10.2908/HSW_PH3_09) with the 21-category sum as denominator. Country-years with completeness at least 0.90 and no flag entered the main sample; fatal accidents required at least 20 cases. Within each country-year, fatal minus non-fatal shares (D_GE4, four or more days of absence) were tested with a 2,000-resample bootstrap, Wilcoxon tests and Benjamini-Hochberg correction.

**Results:** In 2024, main samples were 13 non-fatal and 10 fatal countries. The top non-fatal shares were buildings and surfaces at ground level (28.00%), materials and debris (17.80%), buildings and surfaces above ground level (8.42%), conveying, transport and storage systems (8.38%) and non-powered hand tools (6.55%). Fatal leaders were land vehicles (23.08%), ground-level buildings and surfaces (15.25%) and materials and debris (9.37%). In eight paired countries, differences (exploratory q = 0.0363 unless stated) were +15.98 percentage points for land vehicles (8 of 8 positive), −12.17 for ground-level buildings and surfaces (q = 0.0450), −8.32 for materials and debris, −6.04 for non-powered hand tools (0 of 8 positive) and +4.29 for portable or mobile machines and equipment (q = 0.0363). In 2014, 11 pairs were directionally consistent, and no category passed the Benjamini-Hochberg threshold for 2014-2024 change.

**Conclusions:** Severity gradients were directionally consistent for 19 of 21 categories, with higher fatal shares for land vehicles and portable or mobile machines and equipment and higher non-fatal shares for buildings and debris. No trend is inferred and results are not extrapolated to Europe. Reporting should state denominator, completeness rule and zero-reporting countries.

**Keywords:** Safety engineering; Occupational accidents; Contact mode; Material agent; Severity; Eurostat ESAW

## 1 Introduction

Work-related causes led to about 2.9 million deaths in 2019, of which occupational injuries accounted for about 320,000 [1]. In Europe, accidents at work are recorded with harmonised variables under the European Statistics on Accidents at Work (ESAW) framework [2], and Eurostat publishes annual accident counts by severity and material agent of the contact mode in table hsw_ph3_09 [3]. The material agent is the physical object or medium involved in the contact mode, and its composition describes the distribution of recorded accidents across physical objects.

Most existing studies are single-country, single-sector or single-event-type. Jacinto and Guedes Soares used ESAW variables in Portuguese mining and quarrying to distinguish the causal chains of fatal and non-fatal accidents [4]. Lombardi et al. built a risk profile from electrocution fatalities in construction [5]. Molinero-Ruiz et al. assessed the reliability and validity of ESAW variable coding [6]. Later work analysed variables associated with the severity of falls from height in Spain [7], described fatal occupational accidents in Spain [8], examined the industry context of work-related head injuries in Finland [9], analysed key factors of crane-related accidents in Spanish construction [10], and reported the causative agents of fatal accidents in an industrial city in Russia [11]. These studies have not compared the cross-country composition of the 21 material-agent categories under a harmonised definition or estimated within-country-year severity differences.

Two further lines of evidence define the gap. Reporting completeness shapes what recorded counts mean: using four International Labour Organization datasets, Moon estimated that missed reporting of non-fatal occupational injuries ranges from 11% to 87% across countries [12]. Mechanism-specific profiles have been described within a single country: Benkhalifa analysed 34,699 compensated claims in Tunisia and reported sector-specific injury profiles and severity burden across six injury mechanisms [13]. Neither line combines material-agent composition with a harmonised denominator, a completeness threshold and within-country-year pairing across countries.

This study uses hsw_ph3_09 to describe the material-agent composition of recorded fatal and non-fatal occupational accidents in 31 countries in 2014 and 30 countries in 2024, to estimate within-country-year paired differences between fatal and non-fatal shares, and to conduct sensitivity analyses for the completeness threshold, the fatal-count threshold, the denominator definition and the EU27 aggregate reference. Compared with the Eurostat table and EU aggregate data, we add a uniform completeness threshold, exclusion of zero-reporting countries, within-country-year paired differences and handling of break flags in the series. This is a descriptive ecological analysis that does not estimate incidence rates, individual risk or causal effects, and it is reported according to the STROBE statement [14].

## 2 Methods

### 2.1 Data source and measures

The analysis used Eurostat table hsw_ph3_09 (DOI: 10.2908/HSW_PH3_09, metadata updated on 21 October 2026) [3], with recording rules following the ESAW summary methodology [2]. Data were retrieved from the Eurostat API on 26 December 2026 and cover 31 countries for 2014 to 2024 (11 years), with 2014 and 2024 as the main comparison years. The analysis used activity TOTAL, sex total T, age TOTAL and unit NR (counts). Severity comprises D_GE4 (non-fatal accidents causing four days or more of absence from work) and FAT (fatal accidents). Material agents comprise TOTAL and 21 MAT categories (MAT_0100 to MAT_9900). The share of category m was computed as:

$$
\mathrm{Share}_{m}=\frac{N_{m}}{\sum_{k=1}^{21}N_{k}}\times 100\%
$$

where N_m is the number of accidents in category m. Completeness C was defined as sum21 divided by TOTAL, and the unclassified residual was TOTAL minus sum21. The table contains no NSP or UNK category, so the gap appears as an unclassified residual. The main definition used sum21 to reflect the relative composition within the 21 categories. The official TOTAL includes the unclassified residual and was used only as a sensitivity reference (2024 main-sample completeness medians 95.61% and 98.99%, see Section 3.4).

### 2.2 Sample construction and definitions

A country-year was valid when TOTAL was greater than 0, sum21 was greater than 0 and all 21 MAT cells had values. A zero-reporting country-year was one where TOTAL had a value while all 21 MAT categories were 0. These were treated as non-reported, not as zero shares, and because sum21 was 0 they failed the validity rule and were excluded from all shares. Country-years with a decomposition completeness of at least 0.90 and no status flag entered the main sample. The 0.90 threshold was set in the analysis plan as the primary cut-off, with 0.80, 0.85 and 0.95 examined in sensitivity analyses. The FAT main sample additionally required a TOTAL of at least 20 accidents. Within-country-year pairing required both severities to be in the main sample in the same year. Cross-year pairing required a country to be in the main sample of the same severity in both 2014 and 2024. Both severities had no status flag in all 31 countries in 2014 and 30 countries in 2024. Intermediate years contain b flags, and 2020 had breaks in 29 countries and was not used as a trend anchor.

### 2.3 Statistical analysis and reporting

Shares and paired differences were summarised by cross-country median, interquartile range (Q1 and Q3) and number of contributing countries n. Quartiles were computed with the inclusive method. 95% confidence intervals used country-level bootstrap resampling with replacement (2,000 resamples, seed 20261226). Within-country-year paired differences (fatal minus non-fatal shares) were tested with the two-sided Wilcoxon signed-rank test (approximation with tie correction), an exact sign test and a 20,000-draw sign-flip permutation test. q values were Benjamini-Hochberg adjusted across the 21 categories. The 2024 and 2014 main pairs comprised only 8 and 11 pairs, and all 21 categories are reported in Supplementary Table S4. Because shares and paired differences are constrained to sum to 100% and to zero respectively, categories are not independent (20-dimensional simplex) and BH q values serve only as an exploratory reference, interpreted as share redistribution. Sensitivity analyses covered completeness thresholds from 0.80 to 0.95, FAT count thresholds from 0 to 50 accidents, the official TOTAL denominator and the EU27_2020 aggregate reference. Missing values were not imputed. Analyses were performed in Python 3.14 (NumPy, pandas, SciPy). The analysis plan was not registered.

### 2.4 Bias and missingness

Potential biases include between-country differences in recording and coding, completeness gaps from zero and partial reporting, small fatal counts, series-break flags and ecological confounding. In 2024 the main samples exclude Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway, or their complete decomposition. In 2024 the lowest D_GE4 completeness values were France at 4.69%, Switzerland at 36.95%, Italy at 78.05% and Lithuania at 80.40%, and Germany, a zero-reporting country, still recorded 761,309 D_GE4 accidents. The source table contains breakdowns by sex, age and activity, and only TOTAL aggregates were used here.

## 3 Results

### 3.1 Sample and reporting completeness

Table 1 summarises the sample flow and reporting completeness, and Fig. 1 shows completeness by country. In 2014, of 31 countries, 23 were valid for both D_GE4 and FAT and 8 were zero-reporting countries (BE, DE, IS, MT, NL, NO, SE and UK), with median completeness of 93.20% and 92.68%. At completeness thresholds of 0.80, 0.85, 0.90 and 0.95, 18, 17, 16 and 8 countries entered D_GE4 and 16, 16, 15 and 9 entered FAT, giving main samples of 16 countries for D_GE4 and 13 for FAT. In 2024, of 30 countries (the UK missing), 22 were valid for D_GE4 with 8 zero-reporting countries (BE, DE, DK, IS, MT, NL, NO and SE), and 21 were valid for FAT with 9 zero-reporting countries (the same plus IE), with median completeness of 93.53% and 94.55%. At thresholds of 0.80, 0.85, 0.90 and 0.95, 18, 15, 13 and 8 countries entered D_GE4 and 14, 13, 13 and 10 entered FAT. Applying the additional requirement of at least 20 fatal accidents left 11, 10, 10 and 8 countries, and the main samples were 13 countries for D_GE4 and 10 for FAT. The 10 countries in the 2024 FAT main sample had between 25 and 402 fatal accidents, with a median of 91.5. Intermediate years contained 1,562 b-flagged cells, 29 countries had breaks in 2020, and the main comparison years had no flags.

### 3.2 Composition in 2014 and 2024

Table 2 and Fig. 2 show the cross-country median shares of the 21 material-agent categories in the main samples. In 2024, among the 13 D_GE4 main-sample countries, the leading categories were buildings and surfaces at ground level at 28.00% (IQR 21.16% to 28.89%), materials and debris at 17.80% (15.89% to 20.66%), buildings and surfaces above ground level at 8.42% (7.64% to 8.70%), conveying, transport and storage systems at 8.38% (6.84% to 9.26%) and non-powered hand tools at 6.55% (4.60% to 7.90%), with the top five accounting for 69.15%. In 2024, among the 10 FAT main-sample countries, the leading categories were land vehicles at 23.08% (IQR 18.68% to 25.70%), buildings and surfaces at ground level at 15.25% (13.30% to 26.70%), materials and debris at 9.37% (6.61% to 12.90%), living organisms and human beings at 6.30% (4.13% to 6.70%) and conveying, transport and storage systems at 5.64% (1.28% to 6.14%), with the top five accounting for 59.64%. Hand tools with power source unspecified were 0 in all 10 countries, and the other categories with a median of 0 in the 2024 FAT main sample were hand-held or hand-guided mechanical tools, safety devices and equipment, office, personal and sports equipment, weapons and appliances, bulk waste and other material agents.

In 2014, the leading categories in the 16 D_GE4 main-sample countries were buildings and surfaces at ground level at 23.90%, materials and debris at 20.80%, buildings and surfaces above ground level at 7.38%, conveying, transport and storage systems at 7.27% and fixed machines and equipment at 7.07%, with the top five accounting for 66.42%. In the 13 FAT main-sample countries they were land vehicles at 26.25%, buildings and surfaces at ground level at 12.50%, materials and debris at 8.00%, living organisms and human beings at 7.69% and portable or mobile machines and equipment at 6.18%, with the top five accounting for 60.62%. Directions in the all-valid comparison were consistent: in 2024 the D_GE4 leaders were buildings and surfaces at ground level at 26.44%, materials and debris at 17.00% and conveying, transport and storage systems at 8.41%, and the FAT leaders were land vehicles at 23.08%, buildings and surfaces at ground level at 16.00% and materials and debris at 8.74%.

### 3.3 Within-country-year severity paired differences

Table 3 and Fig. 3 present the within-country-year FAT minus D_GE4 paired differences. In the 2024 main paired sample of 8 pairs (AT, BG, CZ, ES, HU, LV, PL and RO), the median difference was 15.98 percentage points for land vehicles (IQR 14.06 to 20.04, 95% interval 12.06 to 23.78, 8 of 8 positive, Wilcoxon p = 0.0143, BH q = 0.0363), 4.29 for portable or mobile machines and equipment (interval 0.90 to 7.11, 8 of 8 positive), 2.53 for physical phenomena and natural elements, 2.11 for chemical and biological substances and 1.88 for other transport vehicles (q = 0.0363 throughout). The leading negative differences were ground-level buildings and surfaces at −12.17 (1 positive, 7 negative, q = 0.0450), materials and debris at −8.32 (0 positive, 8 negative, q = 0.0363), non-powered hand tools at −6.04 (0 positive, 8 negative), conveying, transport and storage systems at −3.88 (0 positive, 8 negative) and fixed machines and equipment at −3.72 (1 positive, 7 negative, q = 0.0363 throughout). In the 2014 main paired sample of 11 pairs the directions were the same, with land vehicles at 21.63 (11 of 11 positive, p = 0.0039, q = 0.0202), ground-level buildings and surfaces at −11.62 (q = 0.0388), materials and debris at −12.07 (q = 0.0202), non-powered hand tools at −5.94 (q = 0.0202) and portable or mobile machines and equipment at 5.04 (q = 0.0305). Nineteen categories had the same sign of the median difference in both years: six were positive in both years (land vehicles, portable or mobile machines and equipment, physical phenomena and natural elements, chemical and biological substances, other transport vehicles, and motors and energy transmission and storage systems), and 13 were negative in both years (ground-level buildings and surfaces, materials and debris, hand tools and fixed machines among them). Below-ground buildings and surfaces and living organisms and human beings had different signs. The exact sign test and the sign-flip permutation test were directionally consistent with the Wilcoxon approximation for the leading 2024 categories: for land vehicles, materials and debris, non-powered hand tools and portable or mobile machines and equipment, all eight pairs had the same sign, with exact sign-test p = 0.0078 and permutation p = 0.0075 (Supplementary Table S4, section S4E).

Directions in the all-valid pairs were consistent: in 2024, among 21 pairs, land vehicles was 16.97 (20 positive pairs), materials and debris −9.80 (3 positive pairs), ground-level buildings and surfaces −9.27 (4 positive pairs) and non-powered hand tools −6.09 (0 positive pairs), and in 2014, among 23 pairs, the same four categories were 21.63, −12.07, −9.23 and −5.94. Without the FAT count threshold, the 2024 sample of 11 pairs yielded land vehicles at 16.97 (11 of 11 positive, q = 0.0119), ground-level buildings and surfaces at −11.20, materials and debris at −9.34 and non-powered hand tools at −6.48, with directions consistent with the main sample.

### 3.4 Same-country paired change and sensitivity analyses

Same-country paired change between 2014 and 2024 was a secondary exploratory outcome. Among the 13 D_GE4 main-sample pairs, the median change was +2.44 percentage points for ground-level buildings and surfaces (12 increases, 1 decrease, p = 0.0052, q = 0.1088), −2.17 for materials and debris (2 increases, 11 decreases), −0.71 for fixed machines and equipment (2 increases, 11 decreases) and +0.66 for conveying, transport and storage systems (9 increases, 4 decreases, q = 0.2805 throughout). No category passed the BH threshold of q < 0.05. Among the 9 FAT main-sample pairs no category was significant, and the largest absolute change was land vehicles at −5.77 (1 increase, 7 decreases, q = 0.9679). Among all valid countries, the D_GE4 change for materials and debris was −2.18 (q = 0.0384), a definition that includes low-completeness countries and serves only as a reference.

Sensitivity results are shown in Supplementary Table S3. Directly comparing the main sample with the all-valid baseline, the 2024 D_GE4 median share was 28.00% versus 26.44% for ground-level buildings and surfaces and 17.80% versus 17.00% for materials and debris. Under completeness thresholds of 0.80 to 0.95 and in all valid countries, the 2024 D_GE4 median share of ground-level buildings and surfaces ranged from 26.44% to 28.33%, and the FAT median share of land vehicles was 23.08% throughout. At FAT count thresholds of 0, 10, 20, 30 and 50 accidents, the number of countries was 13, 12, 10, 9 and 9, the number of pairs was 11, 10, 8, 7 and 7, and the paired median difference for land vehicles was 16.97, 17.71, 15.98, 15.00 and 15.00. With the official TOTAL denominator, the 2024 main-sample median completeness was 95.61% for D_GE4 and 98.99% for FAT, differences in the top five shares were all under 0.6 percentage points and the ranking was unchanged. The official EU27_2020 aggregate had a completeness of 35.19% for D_GE4 and 56.15% for FAT in 2014 and 37.25% and 52.27% in 2024, serving only as an incomplete reference. Applying the completeness threshold of 0.90 and the FAT threshold of 20 accidents, the annual number of countries ranged from 16 to 13 for D_GE4 and from 13 to 9 for FAT. Some countries carried b flags in intermediate years, so year-to-year differences are not interpreted as trends.

## 4 Discussion

Based on Eurostat ESAW table hsw_ph3_09 for 2014 and 2024, this study described the composition of 21 material-agent categories and the direction of the severity gradient across two cross-sections. In paired differences, land vehicles had a higher share at the fatal end, whereas ground-level buildings and surfaces, materials and debris, hand tools and fixed machines had higher shares at the non-fatal end. The directions were consistent between 2014 and 2024, in all valid pairs and in the 11-pair sample without the count threshold. The country sets of the two main samples were not identical, no category passed the BH correction for the cross-year change, no trend is inferred, and the results are restricted to countries with complete decomposition and are not extrapolated to Europe as a whole.

Non-fatal accidents were dominated by ground-level buildings and surfaces, materials and debris, buildings and surfaces above ground level, conveying, transport and storage systems and non-powered hand tools. These categories may relate to situations such as falls, being struck by objects or crushing, which is an interpretive inference. The table codes only the material agent and contains no contact mode or injury type, so it cannot separate mechanisms. Benkhalifa reported that sector-specific injury profiles differ across mechanisms, with falls in construction and crushing in mining standing out among six injury mechanisms in Tunisian claims data, and that a composite risk score combining incidence, severity and mechanism diversity placed construction highest [13]. That single-country claims analysis and the present harmonised cross-country composition address complementary questions: the former describes within-country mechanism patterns, and the present study compares the distribution of the same 21 physical-object categories across countries and severities.

Land vehicles had the highest share at the fatal end and the largest paired difference, with a 2024 FAT median share of 23.08% and a paired difference of 15.98 percentage points, compared with 26.25% and 21.63 percentage points in 2014. Fuentes-Bargues et al. reported a strong association between the transport subsector and fatal accidents in Spain [8], Herrera-Pérez et al. reported key links between cranes and material agents [10], and Heimonen et al. reported elevated odds ratios for hand-tool work and machine operation in Finnish work-related head injuries [9]. Heimonen et al. also showed that material-agent-related pathways differ by sector within one country, which supports keeping the two comparisons separate: single-country pathway estimates and cross-country composition. Single-country evidence from Jacinto and Guedes Soares [4], Molinero-Ruiz et al. [6], Rey-Merchán et al. [7] and Pylaeva and Podshivalova [11] provides context for interpretation, whereas this study provides a cross-country within-country-year paired comparison.

Reporting completeness determines how results can be interpreted. The table has no NSP or UNK category, and the unclassified residual is TOTAL minus sum21. In 2024, 8 to 9 countries had a TOTAL value while all 21 categories were 0, including Germany with 761,309 D_GE4 accidents, which is non-reporting rather than no accidents. Partial reporting in Switzerland, France, Italy and Portugal left 2024 D_GE4 completeness at only 36.95%, 4.69%, 78.05% and 63.59%. The EU27 aggregate completeness was only 35.19% to 56.15%, and the ranking of its top four categories differed from the main sample, so it cannot be treated as the composition of the EU as a whole. Moon estimated that missed reporting of non-fatal occupational injuries ranges from 11% to 87% across countries using ILO datasets, which underlines that recorded counts and their cross-country comparability depend on national reporting systems [12]. The main sample applies a 0.90 threshold and excludes zero-reporting countries, with sensitivity shown in Supplementary Table S3. Reporting of composition tables should state the denominator definition and the number of valid reporting units, list non-reporting separately rather than merging it into zeros, and check that the set of reporting units is the same before comparing severities or years within a region, then pair within the same units and attach completeness indicators.

The temporal comparison does not support a trend claim. 2014 and 2024 are two cross-sections, intermediate years contain b flags, 29 countries had breaks in 2020, and the UK is missing in 2024. Among the 13 D_GE4 main-sample pairs, two categories had point estimates with uncorrected p < 0.05, but both BH q values were above 0.05. Among all valid countries the change in materials and debris was −2.18 with q < 0.05, but that definition includes low-completeness countries and is not used as a main temporal conclusion. The two periods are compared only for direction.

This study has limitations. As an ecological analysis of aggregate statistics, results cannot estimate individual risk or causal effects, and shares are not incidence rates. In 2024 the main samples include only 13 countries for D_GE4, 10 for FAT and 8 pairs, so bootstrap intervals and rank-test approximations are imprecise, and Supplementary Table S4 reports exact sign and permutation tests alongside. Shares and paired differences are constrained to the 21-category simplex, so category tests are not independent and BH q values serve only as exploratory reference. The 10 countries in the FAT main sample had 25 to 402 fatal accidents in total, single-category counts were small, and a zero share cannot be read as zero risk. Sex, age and activity strata were not included, and the main sample excludes several large countries, including Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway, so results cannot be extrapolated to Europe as a whole. The eight countries in the 2024 paired sample (AT, BG, CZ, ES, HU, LV, PL and RO) are predominantly in Central and Eastern Europe (seven of the eight, with Spain excepted), and their recording and coding systems may be more similar to one another than to those of the excluded countries. Future analyses could stratify by activity or injury type [13].

## 5 Conclusions

Based on Eurostat ESAW table hsw_ph3_09, among reporting-complete European countries the listed material agents of the contact mode showed directionally consistent severity gradients in 2014 and 2024. Among the main-sample countries with complete decomposition, the 2024 non-fatal leaders in 13 countries were buildings and surfaces at ground level at 28.00%, materials and debris at 17.80%, buildings and surfaces above ground level at 8.42%, conveying, transport and storage systems at 8.38% and non-powered hand tools at 6.55%, and the fatal leaders in 10 countries were land vehicles at 23.08%, buildings and surfaces at ground level at 15.25% and materials and debris at 9.37%. In paired differences, land vehicles and portable or mobile machines and equipment had higher shares at the fatal end, whereas ground-level buildings and surfaces, materials and debris and hand tools had higher shares at the non-fatal end. Directions of the listed categories were consistent in 2014 and 2024, and no category passed the BH correction for within-country change across years. The country sets of the two periods were not identical, no trend is inferred, and results are not extrapolated to Europe as a whole. Reporting composition should state the denominator, the completeness threshold and the handling of zero-reporting countries.

## Declarations

**Ethics approval:** Not applicable. The study analysed publicly available aggregate statistics with no individual-level data.

**Consent to participate and consent for publication:** Not applicable.

**Funding:** The author received no funding for this work.

**Competing interests:** The author declares no competing interests.

**Data availability:** Eurostat ESAW table hsw_ph3_09 (DOI: 10.2908/HSW_PH3_09) is publicly available. Analysis scripts, derived data and result files are available in the public repository https://github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode.

**Code availability:** Analysis code in Python 3.14 is available in the same public repository.

**Author contributions:** Chengxuan Wang conceived the study, performed the data analysis and methodology, produced the visualisation and wrote the original draft.

**Use of artificial intelligence:** Generative artificial intelligence tools were used to assist language editing and part of code drafting. All estimates were checked and verified by the author.

**Reporting guideline:** The study is reported according to the STROBE statement for cross-sectional studies [14], with the completed checklist provided as Supplementary Material S5.

## References

1. Takala J, Hämäläinen P, Sauni R, et al (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health 50(2):73–82. https://doi.org/10.5271/sjweh.4132
2. European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. https://doi.org/10.2785/40882
3. Eurostat (2026) Accidents at work by sex, age, severity, NACE Rev. 2 activity and material agent of contact mode injury (hsw_ph3_09). https://doi.org/10.2908/HSW_PH3_09. Accessed 26 December 2026
4. Jacinto C, Guedes Soares C (2008) The added value of the new ESAW/Eurostat variables in accident analysis in the mining and quarrying industry. J Safety Res 39(6):631–644. https://doi.org/10.1016/j.jsr.2008.10.009
5. Lombardi M, Fargnoli M, Parise G (2019) Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents' databases: a case study in construction sites. Int J Environ Res Public Health 16(23):4748. https://doi.org/10.3390/ijerph16234748
6. Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, et al (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Saf Sci 79:72–79. https://doi.org/10.1016/j.ssci.2015.05.005
7. Rey-Merchán MDC, Gómez-de-Gabriel JM, López-Arquillos A, et al (2021) Analysis of falls from height variables in occupational accidents. Int J Environ Res Public Health 18(24):13417. https://doi.org/10.3390/ijerph182413417
8. Fuentes-Bargues JL, Sánchez-Lite A, González-Gaya C, et al (2023) Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain. Heliyon 9(11):e22219. https://doi.org/10.1016/j.heliyon.2023.e22219
9. Heimonen A, Nousiainen K, Lassila H, Kaukiainen A (2023) Work-related head injury and industry sectors in Finland: causes and circumstances. Int Arch Occup Environ Health 96(4):577–586. https://doi.org/10.1007/s00420-022-01950-9
10. Herrera-Pérez V, Salguero-Caparrós F, Pardo-Ferreira MDC, et al (2023) Key factors in crane-related occupational accidents in the Spanish construction industry (2012–2021). Int J Environ Res Public Health 20(22):7080. https://doi.org/10.3390/ijerph20227080
11. Pylaeva I, Podshivalova M (2026) Occupational accidents in an industrial city: are causative agents' employee- and employer-related? J Occup Health Epidemiol 15(1):56–66. https://doi.org/10.66224/johe.15.1.56
12. Moon J (2022) Missed reporting of nonfatal occupational injuries: estimation using the International Labor Organization datasets. Int Arch Occup Environ Health 95(6):1343–1356. https://doi.org/10.1007/s00420-022-01892-2
13. Benkhalifa A (2026) Sector-specific occupational injury profiles in Tunisia: a national claims analysis with composite risk scoring. Int Arch Occup Environ Health 99(10). https://doi.org/10.1007/s00420-026-02256-w. Advance online publication
14. von Elm E, Altman DG, Egger M, et al (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet 370(9596):1453–1457. https://doi.org/10.1016/S0140-6736(07)61602-X

## Tables

### Table 1 Sample flow and reporting completeness, 2014 and 2024

| Item | 2014 | 2024 |
|---|---|---|
| Countries with TOTAL data | 31 | 30 |
| D_GE4 zero-reporting countries | 8 | 8 |
| D_GE4 valid countries | 23 | 22 |
| FAT valid countries | 23 | 21 |
| Median D_GE4 completeness (range), % | 93.20 (4.38 to 99.59) | 93.53 (4.69 to 100.00) |
| Median FAT completeness (range), % | 92.68 (3.74 to 100.00) | 94.55 (3.13 to 100.00) |
| D_GE4 countries at thresholds 0.80/0.85/0.90/0.95 | 18/17/16/8 | 18/15/13/8 |
| FAT countries at thresholds 0.80/0.85/0.90/0.95 | 16/16/15/9 | 14/13/13/10 |
| D_GE4 main-sample countries | 16 | 13 |
| FAT main-sample countries (TOTAL at least 20) | 13 | 10 |
| Within-country-year main pairs | 11 | 8 |

Note: D_GE4 denotes non-fatal accidents with four or more days of absence, and FAT denotes fatal accidents. Completeness is the sum of the 21 material-agent categories divided by the official TOTAL. Median completeness and range are among valid country-years (zero-reporting countries excluded). A zero-reporting country has a TOTAL value while all 21 categories are 0, and it is not treated as zero shares. Lists of main-sample and zero-reporting countries are in Supplementary Table S1. No status flags were present in 2014 and 2024.

### Table 2 Cross-country median shares of 21 material agents of the contact mode, main samples, 2014 and 2024

| Material agent | D_GE4 2014 (n = 16) | D_GE4 2024 (n = 13) | FAT 2014 (n = 13) | FAT 2024 (n = 10) |
|---|---|---|---|---|
| MAT_0100 Buildings and surfaces at ground level | 23.90 (18.08 to 27.08) | 28.00 (21.16 to 28.89) | 12.50 (6.84 to 23.72) | 15.25 (13.30 to 26.70) |
| MAT_0200 Buildings and surfaces above ground level | 7.38 (5.97 to 8.58) | 8.42 (7.64 to 8.70) | 5.41 (1.28 to 9.38) | 4.77 (1.76 to 9.55) |
| MAT_0300 Buildings and surfaces below ground level | 0.59 (0.45 to 1.08) | 0.58 (0.48 to 1.08) | 2.00 (0.92 to 3.17) | 1.59 (0.00 to 3.04) |
| MAT_0400 Supply and distribution systems for materials | 0.78 (0.55 to 1.07) | 0.57 (0.40 to 0.76) | 0.00 (0.00 to 0.92) | 0.38 (0.00 to 1.15) |
| MAT_0500 Motors and energy transmission and storage systems | 0.58 (0.32 to 0.72) | 0.60 (0.30 to 0.72) | 2.27 (0.00 to 3.75) | 3.63 (1.10 to 4.85) |
| MAT_0600 Non-powered hand tools | 6.84 (5.06 to 7.37) | 6.55 (4.60 to 7.90) | 0.00 (0.00 to 0.39) | 0.25 (0.00 to 1.14) |
| MAT_0700 Hand-held or hand-guided mechanical tools | 3.18 (2.11 to 3.47) | 2.76 (2.22 to 3.16) | 0.00 (0.00 to 0.39) | 0.00 (0.00 to 0.38) |
| MAT_0800 Hand tools, power source unspecified | 0.87 (0.34 to 1.30) | 0.58 (0.33 to 1.02) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| MAT_0900 Portable or mobile machines and equipment | 1.11 (0.64 to 1.97) | 1.06 (0.77 to 2.27) | 6.18 (2.75 to 8.21) | 3.80 (3.15 to 7.15) |
| MAT_1000 Fixed machines and equipment | 7.07 (3.70 to 8.30) | 6.00 (4.19 to 7.27) | 3.17 (1.92 to 4.00) | 3.20 (1.72 to 5.10) |
| MAT_1100 Conveying, transport and storage systems | 7.27 (5.89 to 8.51) | 8.38 (6.84 to 9.26) | 3.85 (3.09 to 5.56) | 5.64 (1.28 to 6.14) |
| MAT_1200 Land vehicles | 5.91 (3.43 to 8.13) | 5.12 (2.98 to 7.09) | 26.25 (18.75 to 32.00) | 23.08 (18.68 to 25.70) |
| MAT_1300 Other transport vehicles | 0.48 (0.34 to 0.76) | 0.47 (0.31 to 0.54) | 2.32 (1.59 to 3.85) | 1.64 (0.88 to 3.01) |
| MAT_1400 Materials, objects, products, machine components, debris and dust | 20.80 (18.19 to 22.11) | 17.80 (15.89 to 20.66) | 8.00 (7.69 to 10.81) | 9.37 (6.61 to 12.90) |
| MAT_1500 Chemical, explosive, radioactive and biological substances | 1.75 (1.32 to 2.12) | 1.77 (1.46 to 1.95) | 4.76 (0.92 to 7.69) | 3.46 (2.07 to 5.88) |
| MAT_1600 Safety devices and equipment | 0.20 (0.13 to 0.28) | 0.23 (0.12 to 0.31) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| MAT_1700 Office, personal and sports equipment, weapons and appliances | 2.65 (2.04 to 3.19) | 3.09 (2.22 to 3.52) | 0.00 (0.00 to 1.16) | 0.00 (0.00 to 0.48) |
| MAT_1800 Living organisms and human beings | 5.20 (4.40 to 8.07) | 5.27 (4.24 to 6.08) | 7.69 (3.85 to 12.00) | 6.30 (4.13 to 6.70) |
| MAT_1900 Bulk waste | 0.25 (0.11 to 0.53) | 0.24 (0.15 to 0.47) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| MAT_2000 Physical phenomena and natural elements | 0.46 (0.27 to 0.95) | 0.36 (0.25 to 1.28) | 1.54 (0.00 to 4.29) | 3.86 (2.72 to 5.95) |
| MAT_9900 Other material agents | 0.97 (0.06 to 2.86) | 0.46 (0.04 to 1.39) | 0.00 (0.00 to 2.63) | 0.00 (0.00 to 0.00) |

Note: Values are cross-country medians (interquartile range) in percent. The denominator of each share is the sum of the 21 material-agent categories. n is the number of countries in the main sample. The D_GE4 main sample requires completeness of at least 0.90 and no flag, and the FAT main sample additionally requires a TOTAL of at least 20 accidents. Quartiles were computed with the inclusive method.

### Table 3 Within-country-year paired differences (fatal minus non-fatal, percentage points), 2024 and 2014, top 12 categories by absolute difference in 2024

| Material agent | 2024 median difference (IQR) | 2024 positive/negative | 2024 95% interval | 2024 p | 2024 BH q | 2014 median difference | 2014 positive/negative | 2014 BH q |
|---|---|---|---|---|---|---|---|---|
| MAT_1200 Land vehicles | 15.98 (14.06 to 20.04) | 8/0 | 12.06 to 23.78 | 0.0143 | 0.0363 | 21.63 | 11/0 | 0.0202 |
| MAT_0100 Buildings and surfaces at ground level | −12.17 (−15.54 to −5.82) | 1/7 | −15.67 to −0.89 | 0.0300 | 0.0450 | −11.62 | 3/8 | 0.0388 |
| MAT_1400 Materials and debris | −8.32 (−14.00 to −6.99) | 0/8 | −14.93 to −6.91 | 0.0143 | 0.0363 | −12.07 | 0/11 | 0.0202 |
| MAT_0600 Non-powered hand tools | −6.04 (−7.43 to −2.89) | 0/8 | −8.12 to −2.29 | 0.0143 | 0.0363 | −5.94 | 0/11 | 0.0202 |
| MAT_0900 Portable or mobile machines and equipment | 4.29 (1.70 to 6.01) | 8/0 | 0.90 to 7.11 | 0.0143 | 0.0363 | 5.04 | 9/2 | 0.0305 |
| MAT_1100 Conveying, transport and storage systems | −3.88 (−6.02 to −2.80) | 0/8 | −8.43 to −2.55 | 0.0143 | 0.0363 | −2.19 | 1/10 | 0.0388 |
| MAT_1000 Fixed machines and equipment | −3.72 (−5.00 to −1.95) | 1/7 | −5.34 to −1.04 | 0.0209 | 0.0363 | −3.58 | 2/9 | 0.0446 |
| MAT_2000 Physical phenomena and natural elements | 2.53 (1.08 to 4.78) | 7/1 | 0.50 to 5.89 | 0.0209 | 0.0363 | 1.07 | 7/4 | 0.0957 |
| MAT_0700 Hand-held or hand-guided mechanical tools | −2.24 (−2.37 to −1.91) | 0/8 | −2.40 to −1.82 | 0.0143 | 0.0363 | −2.42 | 1/10 | 0.0214 |
| MAT_1500 Chemical, explosive, radioactive and biological substances | 2.11 (1.35 to 4.39) | 7/1 | 1.06 to 5.60 | 0.0209 | 0.0363 | 3.04 | 7/4 | 0.0795 |
| MAT_1700 Office, personal and sports equipment, weapons and appliances | −2.09 (−2.75 to −1.53) | 0/8 | −3.23 to −0.67 | 0.0143 | 0.0363 | −1.71 | 3/8 | 0.1313 |
| MAT_1300 Other transport vehicles | 1.88 (0.83 to 2.77) | 7/1 | 0.80 to 2.86 | 0.0209 | 0.0363 | 1.48 | 9/2 | 0.0388 |

Note: Paired difference is the within-country-year FAT share minus the D_GE4 share, with positive values indicating a higher fatal share. The 12 categories are ranked by absolute difference in 2024. There were 8 main pairs in 2024 and 11 in 2014, with country lists in Supplementary Table S1. 95% intervals are from 2,000 country bootstrap resamples (seed 20261226), p is the two-sided Wilcoxon signed-rank test (tie-corrected normal approximation), and q is the Benjamini-Hochberg correction across the 21 categories. All 21 categories for the main pairs, exact sign tests and permutation tests are in Supplementary Table S4.

## Figure legends

**Fig. 1** Decomposition completeness by country, 2014 and 2024 (D_GE4 and FAT). Horizontal line: 0.90 threshold. Zero-reporting countries are marked 0. Source data: Figure1_source.csv.

**Fig. 2** Median shares of the 21 material-agent categories in the 2024 main samples: Panel A, D_GE4 (n = 13), Panel B, FAT (n = 10). Source data: Figure2_source.csv.

**Fig. 3** Within-country-year paired difference between fatal and non-fatal shares, 2024 main pairs (n = 8) and 2014 main pairs (n = 11). Points and intervals are medians and bootstrap 95% intervals. Source data: Figure3_source.csv.

## Supplementary material

- Supplementary Table S1: completeness by country and threshold country lists
- Supplementary Table S2: annual descriptive series and flags
- Supplementary Table S3: sensitivity to completeness threshold, FAT count threshold, denominator definition and EU27 aggregate
- Supplementary Table S4: all valid pairs, sign tests and permutation tests
- Supplementary Figure S1: sensitivity to completeness and FAT count thresholds
- Supplementary Material S5: STROBE checklist
