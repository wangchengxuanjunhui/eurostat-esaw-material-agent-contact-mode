# Supplementary Table S4 All-valid paired differences and changes with Wilcoxon, sign and permutation tests

> Data source: stage 2 `results_stage2.json` (`paired_fat_minus_ge4`, `change_2014_2024`). The paired difference is the within-country-year FAT share minus the D_GE4 share, with positive values indicating a higher fatal share. Bootstrap intervals use 2,000 country resamples (seed 20261226), p is the two-sided Wilcoxon test, the sign test is an exact binomial test, the permutation test uses 20,000 sign-flip draws of the mean, and BH q is the Benjamini-Hochberg correction across the 21 categories based on the Wilcoxon p.


## S4A All-valid within-country-year pairs in 2024 (FAT minus D_GE4, n=21 pairs)

In 2024 there were 21 all-valid pairs: AT, BG, CH, CY, CZ, EE, EL, ES, FI, FR, HR, HU, IT, LT, LU, LV, PL, PT, RO, SI, SK. All valid means both severities were valid with completeness at least 0.90 and no flag, without a FAT count threshold.

| Material agent | Category | Median difference (pp) | IQR (pp) | Positive/Negative/Zero | Bootstrap 95% interval (pp) | Wilcoxon p | Sign test p | Permutation mean p | BH q |
|---|---|---|---|---|---|---|---|---|---|
| MAT_0100 | Buildings and surfaces at ground level | -9.27 | -15.50 to -3.46 | 4/17/0 | -15.07 to -5.05 | 0.0067 | 0.0072 | 0.0031 | 0.0128 |
| MAT_0200 | Buildings and surfaces above ground level | -1.35 | -5.10 to 5.87 | 8/13/0 | -4.30 to 2.48 | 1.0000 | 0.3833 | 0.5610 | 1.0000 |
| MAT_0300 | Buildings and surfaces below ground level | -0.27 | -0.53 to 1.36 | 7/13/1 | -0.51 to 0.38 | 0.9553 | 0.2632 | 0.1723 | 1.0000 |
| MAT_0400 | Supply and distribution systems for materials | -0.39 | -0.57 to 0.00 | 5/15/1 | -0.54 to -0.05 | 0.2549 | 0.0414 | 0.9977 | 0.3148 |
| MAT_0500 | Motors and energy transmission and storage systems | 2.42 | -0.08 to 3.85 | 14/7/0 | -0.03 to 3.29 | 0.0083 | 0.1892 | 0.0009 | 0.0144 |
| MAT_0600 | Non-powered hand tools | -6.09 | -7.60 to -3.20 | 0/20/1 | -7.20 to -4.46 | <0.0001 | <0.0001 | <0.0001 | 0.0005 |
| MAT_0700 | Hand-held or hand-guided mechanical tools | -2.36 | -3.04 to -1.94 | 0/20/1 | -2.89 to -2.01 | <0.0001 | <0.0001 | <0.0001 | 0.0005 |
| MAT_0800 | Hand tools, power source unspecified | -0.75 | -1.08 to -0.25 | 0/18/3 | -1.03 to -0.33 | 0.0002 | <0.0001 | <0.0001 | 0.0006 |
| MAT_0900 | Portable or mobile machines and equipment | 4.65 | 1.42 to 11.97 | 18/2/1 | 1.97 to 7.11 | 0.0002 | 0.0004 | <0.0001 | 0.0006 |
| MAT_1000 | Fixed machines and equipment | -3.69 | -6.02 to -1.80 | 3/18/0 | -5.44 to -2.44 | 0.0002 | 0.0015 | <0.0001 | 0.0006 |
| MAT_1100 | Conveying, transport and storage systems | -2.88 | -5.21 to 1.10 | 6/15/0 | -5.14 to -0.96 | 0.0476 | 0.0784 | 0.0450 | 0.0701 |
| MAT_1200 | Land vehicles | 16.97 | 8.00 to 23.78 | 20/1/0 | 9.12 to 19.90 | <0.0001 | <0.0001 | <0.0001 | 0.0005 |
| MAT_1300 | Other transport vehicles | 0.00 | -0.40 to 0.85 | 9/10/2 | -0.32 to 0.80 | 0.2197 | 1.0000 | 0.1010 | 0.2883 |
| MAT_1400 | Materials, objects, products, machine components, debris and dust | -9.80 | -16.09 to -4.23 | 3/18/0 | -14.93 to -6.91 | 0.0025 | 0.0015 | 0.0036 | 0.0052 |
| MAT_1500 | Chemical, explosive, radioactive and biological substances | -0.09 | -1.15 to 2.54 | 10/11/0 | -1.07 to 1.68 | 0.3480 | 1.0000 | 0.0883 | 0.4060 |
| MAT_1600 | Safety devices and equipment | -0.23 | -0.34 to -0.15 | 1/20/0 | -0.31 to -0.17 | 0.0010 | <0.0001 | 0.0034 | 0.0022 |
| MAT_1700 | Office, personal and sports equipment, weapons and appliances | -2.50 | -3.66 to -1.92 | 0/21/0 | -3.52 to -1.96 | <0.0001 | <0.0001 | <0.0001 | 0.0005 |
| MAT_1800 | Living organisms and human beings | 0.56 | -2.91 to 2.17 | 12/9/0 | -2.66 to 1.67 | 0.8620 | 0.6636 | 0.6598 | 0.9528 |
| MAT_1900 | Bulk waste | -0.23 | -0.37 to -0.11 | 1/19/1 | -0.32 to -0.11 | 0.0001 | <0.0001 | <0.0001 | 0.0005 |
| MAT_2000 | Physical phenomena and natural elements | 1.31 | -0.09 to 5.89 | 13/7/1 | -0.08 to 4.41 | 0.0105 | 0.2632 | 0.0037 | 0.0170 |
| MAT_9900 | Other material agents | -0.02 | -0.46 to 0.00 | 3/12/6 | -0.27 to 0.00 | 0.0501 | 0.0352 | 0.1878 | 0.0701 |

## S4B All-valid within-country-year pairs in 2014 (FAT minus D_GE4, n=23 pairs)

In 2014 there were 23 all-valid pairs: AT, BG, CH, CY, CZ, DK, EE, EL, ES, FI, FR, HR, HU, IE, IT, LT, LU, LV, PL, PT, RO, SI, SK. All valid means both severities were valid with completeness at least 0.90 and no flag, without a FAT count threshold.

| Material agent | Category | Median difference (pp) | IQR (pp) | Positive/Negative/Zero | Bootstrap 95% interval (pp) | Wilcoxon p | Sign test p | Permutation mean p | BH q |
|---|---|---|---|---|---|---|---|---|---|
| MAT_0100 | Buildings and surfaces at ground level | -9.23 | -13.71 to -2.76 | 3/20/0 | -10.59 to -6.14 | 0.0001 | 0.0005 | <0.0001 | 0.0004 |
| MAT_0200 | Buildings and surfaces above ground level | -2.44 | -4.77 to 1.68 | 7/16/0 | -4.19 to -0.06 | 0.1402 | 0.0931 | 0.2597 | 0.1732 |
| MAT_0300 | Buildings and surfaces below ground level | 0.84 | -0.36 to 2.97 | 14/8/1 | -0.19 to 2.68 | 0.0103 | 0.2863 | 0.0038 | 0.0179 |
| MAT_0400 | Supply and distribution systems for materials | -0.41 | -0.77 to 0.09 | 7/15/1 | -0.61 to 0.08 | 0.2297 | 0.1338 | 0.8207 | 0.2538 |
| MAT_0500 | Motors and energy transmission and storage systems | 1.80 | -0.32 to 3.06 | 14/9/0 | -0.31 to 2.38 | 0.0111 | 0.4049 | 0.0022 | 0.0179 |
| MAT_0600 | Non-powered hand tools | -5.94 | -6.90 to -3.71 | 0/22/1 | -6.86 to -4.15 | <0.0001 | <0.0001 | <0.0001 | 0.0003 |
| MAT_0700 | Hand-held or hand-guided mechanical tools | -2.71 | -3.44 to -1.92 | 1/21/1 | -3.40 to -2.13 | <0.0001 | <0.0001 | <0.0001 | 0.0003 |
| MAT_0800 | Hand tools, power source unspecified | -0.78 | -1.15 to -0.35 | 0/21/2 | -1.01 to -0.39 | <0.0001 | <0.0001 | <0.0001 | 0.0003 |
| MAT_0900 | Portable or mobile machines and equipment | 4.85 | 0.32 to 10.49 | 17/5/1 | 0.81 to 7.10 | 0.0007 | 0.0169 | 0.0001 | 0.0022 |
| MAT_1000 | Fixed machines and equipment | -3.17 | -6.08 to -1.54 | 4/19/0 | -5.56 to -1.73 | 0.0078 | 0.0026 | 0.0053 | 0.0149 |
| MAT_1100 | Conveying, transport and storage systems | -2.19 | -4.25 to -1.51 | 3/20/0 | -4.25 to -1.52 | 0.0016 | 0.0005 | 0.0559 | 0.0043 |
| MAT_1200 | Land vehicles | 21.63 | 12.77 to 28.17 | 22/1/0 | 13.07 to 26.69 | <0.0001 | <0.0001 | <0.0001 | 0.0003 |
| MAT_1300 | Other transport vehicles | 1.31 | -0.13 to 3.29 | 15/7/1 | 0.00 to 3.26 | 0.0023 | 0.1338 | 0.0007 | 0.0053 |
| MAT_1400 | Materials, objects, products, machine components, debris and dust | -12.07 | -16.48 to -7.67 | 1/22/0 | -15.53 to -9.36 | <0.0001 | <0.0001 | <0.0001 | 0.0003 |
| MAT_1500 | Chemical, explosive, radioactive and biological substances | 2.70 | -1.15 to 4.73 | 12/11/0 | -1.04 to 3.74 | 0.0297 | 1.0000 | 0.0116 | 0.0445 |
| MAT_1600 | Safety devices and equipment | -0.19 | -0.25 to -0.12 | 2/21/0 | -0.24 to -0.12 | 0.0049 | <0.0001 | 0.6427 | 0.0103 |
| MAT_1700 | Office, personal and sports equipment, weapons and appliances | -2.69 | -3.22 to -0.23 | 6/17/0 | -3.14 to -1.21 | 0.0914 | 0.0347 | 0.1005 | 0.1200 |
| MAT_1800 | Living organisms and human beings | -1.32 | -4.36 to 3.52 | 9/14/0 | -4.36 to 0.53 | 0.4748 | 0.4049 | 0.4923 | 0.4748 |
| MAT_1900 | Bulk waste | -0.24 | -0.53 to -0.01 | 4/17/2 | -0.36 to -0.11 | 0.0340 | 0.0072 | 0.9979 | 0.0476 |
| MAT_2000 | Physical phenomena and natural elements | -0.07 | -0.27 to 2.42 | 10/13/0 | -0.27 to 2.29 | 0.2069 | 0.6776 | 0.0179 | 0.2413 |
| MAT_9900 | Other material agents | -0.12 | -1.42 to 0.00 | 4/13/6 | -0.92 to 0.00 | 0.2559 | 0.0490 | 0.5098 | 0.2687 |

## S4C All-valid within-country change from 2014 to 2024 for D_GE4 (n=22 pairs)

There were 22 all-valid cross-year pairs for D_GE4: AT, BG, CH, CY, CZ, EE, EL, ES, FI, FR, HR, HU, IE, IT, LT, LU, LV, PL, PT, RO, SI, SK. The change is the 2024 country share minus the 2014 country share in percentage points and is a secondary exploratory analysis.

| Material agent | Category | Median change (pp) | IQR (pp) | Up/Down/Zero | Bootstrap 95% interval (pp) | Wilcoxon p | Sign test p | Permutation mean p | BH q |
|---|---|---|---|---|---|---|---|---|---|
| MAT_0100 | Buildings and surfaces at ground level | 2.45 | 0.58 to 4.45 | 18/4/0 | 1.01 to 3.95 | 0.0085 | 0.0043 | 0.0134 | 0.0897 |
| MAT_0200 | Buildings and surfaces above ground level | 0.22 | -0.35 to 1.05 | 13/9/0 | -0.22 to 0.73 | 0.3464 | 0.5235 | 0.6322 | 0.6614 |
| MAT_0300 | Buildings and surfaces below ground level | 0.02 | -0.27 to 0.21 | 12/9/1 | -0.19 to 0.16 | 0.8894 | 0.6636 | 0.9286 | 0.9339 |
| MAT_0400 | Supply and distribution systems for materials | -0.02 | -0.27 to 0.16 | 8/13/1 | -0.18 to 0.08 | 0.5090 | 0.3833 | 0.7082 | 0.7635 |
| MAT_0500 | Motors and energy transmission and storage systems | -0.04 | -0.23 to 0.05 | 9/13/0 | -0.22 to 0.03 | 0.1727 | 0.5235 | 0.0924 | 0.4167 |
| MAT_0600 | Non-powered hand tools | 0.06 | -0.43 to 0.66 | 12/9/1 | -0.37 to 0.36 | 0.7022 | 0.6636 | 0.6064 | 0.7761 |
| MAT_0700 | Hand-held or hand-guided mechanical tools | -0.26 | -0.51 to 0.10 | 6/15/1 | -0.45 to 0.01 | 0.1984 | 0.0784 | 0.2675 | 0.4167 |
| MAT_0800 | Hand tools, power source unspecified | 0.00 | -0.39 to 0.19 | 10/10/2 | -0.28 to 0.07 | 0.9851 | 1.0000 | 0.9339 | 0.9851 |
| MAT_0900 | Portable or mobile machines and equipment | 0.02 | -0.21 to 0.42 | 11/10/1 | -0.18 to 0.33 | 0.4042 | 1.0000 | 0.2999 | 0.7073 |
| MAT_1000 | Fixed machines and equipment | -0.37 | -1.24 to 0.20 | 6/16/0 | -1.13 to -0.06 | 0.1353 | 0.0525 | 0.9641 | 0.4167 |
| MAT_1100 | Conveying, transport and storage systems | 0.78 | -0.50 to 2.29 | 14/8/0 | -0.22 to 1.86 | 0.0978 | 0.2863 | 0.1102 | 0.4167 |
| MAT_1200 | Land vehicles | -0.34 | -0.97 to 0.27 | 9/13/0 | -0.50 to 0.15 | 0.1941 | 0.5235 | 0.2024 | 0.4167 |
| MAT_1300 | Other transport vehicles | -0.02 | -0.15 to 0.13 | 10/11/1 | -0.14 to 0.07 | 0.6265 | 1.0000 | 0.5499 | 0.7761 |
| MAT_1400 | Materials, objects, products, machine components, debris and dust | -2.18 | -3.99 to -0.48 | 4/18/0 | -3.57 to -0.53 | 0.0018 | 0.0043 | 0.0014 | 0.0384 |
| MAT_1500 | Chemical, explosive, radioactive and biological substances | -0.06 | -0.30 to 0.20 | 10/12/0 | -0.28 to 0.13 | 0.6968 | 0.8318 | 0.3370 | 0.7761 |
| MAT_1600 | Safety devices and equipment | 0.01 | -0.05 to 0.09 | 13/9/0 | -0.04 to 0.07 | 0.6263 | 0.5235 | 0.4008 | 0.7761 |
| MAT_1700 | Office, personal and sports equipment, weapons and appliances | 0.23 | -0.07 to 0.63 | 15/7/0 | -0.01 to 0.56 | 0.0914 | 0.1338 | 0.1555 | 0.4167 |
| MAT_1800 | Living organisms and human beings | -0.63 | -1.00 to 0.30 | 7/15/0 | -0.87 to 0.09 | 0.1941 | 0.1338 | 0.1877 | 0.4167 |
| MAT_1900 | Bulk waste | -0.01 | -0.12 to 0.10 | 10/12/0 | -0.11 to 0.07 | 0.6730 | 0.8318 | 0.4361 | 0.7761 |
| MAT_2000 | Physical phenomena and natural elements | -0.09 | -0.19 to 0.16 | 7/15/0 | -0.17 to 0.04 | 0.4954 | 0.1338 | 0.9279 | 0.7635 |
| MAT_9900 | Other material agents | -0.02 | -0.71 to 0.04 | 7/11/4 | -0.44 to 0.02 | 0.1071 | 0.4807 | 0.1152 | 0.4167 |

## S4D All-valid within-country change from 2014 to 2024 for FAT (n=21 pairs)

There were 21 all-valid cross-year pairs for FAT: AT, BG, CH, CY, CZ, EE, EL, ES, FI, FR, HR, HU, IT, LT, LU, LV, PL, PT, RO, SI, SK. The change is the 2024 country share minus the 2014 country share in percentage points and is a secondary exploratory analysis.

| Material agent | Category | Median change (pp) | IQR (pp) | Up/Down/Zero | Bootstrap 95% interval (pp) | Wilcoxon p | Sign test p | Permutation mean p | BH q |
|---|---|---|---|---|---|---|---|---|---|
| MAT_0100 | Buildings and surfaces at ground level | 2.09 | -1.79 to 8.33 | 15/6/0 | 1.34 to 6.29 | 0.1491 | 0.0784 | 0.2430 | 0.6264 |
| MAT_0200 | Buildings and surfaces above ground level | 1.34 | 0.00 to 4.91 | 13/4/4 | 0.00 to 4.72 | 0.0976 | 0.0490 | 0.1207 | 0.6264 |
| MAT_0300 | Buildings and surfaces below ground level | -1.07 | -2.63 to 0.00 | 4/12/5 | -2.00 to 0.00 | 0.2663 | 0.0768 | 0.4123 | 0.6553 |
| MAT_0400 | Supply and distribution systems for materials | 0.00 | 0.00 to 0.42 | 6/4/11 | 0.00 to 0.00 | 1.0000 | 0.7539 | 0.9287 | 1.0000 |
| MAT_0500 | Motors and energy transmission and storage systems | 0.00 | -1.00 to 1.71 | 10/7/4 | -0.98 to 0.85 | 0.6700 | 0.6291 | 0.4013 | 0.8794 |
| MAT_0600 | Non-powered hand tools | 0.00 | 0.00 to 0.00 | 5/4/12 | 0.00 to 0.00 | 0.3433 | 1.0000 | 0.2873 | 0.6553 |
| MAT_0700 | Hand-held or hand-guided mechanical tools | 0.00 | 0.00 to 0.00 | 4/3/14 | 0.00 to 0.00 | 1.0000 | 1.0000 | 0.6231 | 1.0000 |
| MAT_0800 | Hand tools, power source unspecified | 0.00 | 0.00 to 0.00 | 1/1/19 | 0.00 to 0.00 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| MAT_0900 | Portable or mobile machines and equipment | 0.00 | -2.23 to 4.62 | 9/9/3 | -2.06 to 1.79 | 0.8788 | 1.0000 | 0.8492 | 1.0000 |
| MAT_1000 | Fixed machines and equipment | 0.00 | -1.31 to 1.56 | 8/9/4 | -1.26 to 1.22 | 0.9434 | 1.0000 | 0.7677 | 1.0000 |
| MAT_1100 | Conveying, transport and storage systems | 0.45 | -2.63 to 3.69 | 13/6/2 | 0.00 to 1.92 | 0.4326 | 0.1671 | 0.5756 | 0.6988 |
| MAT_1200 | Land vehicles | -4.51 | -10.67 to 4.30 | 7/13/1 | -8.02 to 4.28 | 0.2627 | 0.2632 | 0.2339 | 0.6553 |
| MAT_1300 | Other transport vehicles | 0.00 | -2.09 to 0.00 | 4/10/7 | -1.22 to 0.00 | 0.0596 | 0.1796 | 0.0585 | 0.6258 |
| MAT_1400 | Materials, objects, products, machine components, debris and dust | 0.00 | -4.55 to 7.12 | 10/10/1 | -2.68 to 5.67 | 0.5135 | 1.0000 | 0.4223 | 0.7703 |
| MAT_1500 | Chemical, explosive, radioactive and biological substances | -1.28 | -4.08 to 0.00 | 5/11/5 | -4.00 to 0.00 | 0.1873 | 0.2101 | 0.2091 | 0.6553 |
| MAT_1600 | Safety devices and equipment | 0.00 | 0.00 to 0.00 | 1/4/16 | 0.00 to 0.00 | 0.4185 | 0.3750 | 0.4416 | 0.6988 |
| MAT_1700 | Office, personal and sports equipment, weapons and appliances | 0.00 | -0.64 to 0.00 | 3/8/10 | -0.57 to 0.00 | 0.0367 | 0.2266 | 0.0200 | 0.6258 |
| MAT_1800 | Living organisms and human beings | 0.00 | -3.67 to 5.43 | 10/9/2 | -3.60 to 5.16 | 0.6435 | 1.0000 | 0.6719 | 0.8794 |
| MAT_1900 | Bulk waste | 0.00 | 0.00 to 0.00 | 2/4/15 | 0.00 to 0.00 | 0.1422 | 0.6875 | 0.1245 | 0.6264 |
| MAT_2000 | Physical phenomena and natural elements | 0.00 | -0.20 to 3.09 | 9/6/6 | 0.00 to 1.45 | 0.3203 | 0.6072 | 0.3184 | 0.6553 |
| MAT_9900 | Other material agents | 0.00 | -1.51 to 0.00 | 2/7/12 | -0.71 to 0.00 | 0.2863 | 0.1797 | 0.2190 | 0.6553 |

## S4E Sign and permutation tests in the main paired samples (2024 n=8 pairs, 2014 n=11 pairs)

| Material agent | Category | 2024 median difference (pp) | 2024 sign test p | 2024 permutation mean p | 2024 BH q | 2014 median difference (pp) | 2014 sign test p | 2014 permutation mean p | 2014 BH q |
|---|---|---|---|---|---|---|---|---|---|
| MAT_0100 | Buildings and surfaces at ground level | -12.17 | 0.0703 | 0.0229 | 0.0450 | -11.62 | 0.2266 | 0.0103 | 0.0388 |
| MAT_0200 | Buildings and surfaces above ground level | -1.56 | 0.7266 | 1.0000 | 1.0000 | -2.44 | 0.5488 | 0.4176 | 0.3787 |
| MAT_0300 | Buildings and surfaces below ground level | -0.28 | 0.7266 | 0.2973 | 0.7626 | 1.41 | 0.0654 | 0.0092 | 0.0388 |
| MAT_0400 | Supply and distribution systems for materials | -0.13 | 0.7266 | 0.4044 | 0.7626 | -0.41 | 0.5488 | 0.3617 | 0.4585 |
| MAT_0500 | Motors and energy transmission and storage systems | 1.83 | 0.2891 | 0.0297 | 0.0592 | 1.23 | 0.5488 | 0.0265 | 0.0957 |
| MAT_0600 | Non-powered hand tools | -6.04 | 0.0078 | 0.0075 | 0.0363 | -5.94 | 0.0010 | 0.0008 | 0.0202 |
| MAT_0700 | Hand-held or hand-guided mechanical tools | -2.24 | 0.0078 | 0.0075 | 0.0363 | -2.42 | 0.0117 | 0.0020 | 0.0214 |
| MAT_0800 | Hand tools, power source unspecified | -0.66 | 0.0156 | 0.0153 | 0.0363 | -0.96 | 0.0010 | 0.0008 | 0.0202 |
| MAT_0900 | Portable or mobile machines and equipment | 4.29 | 0.0078 | 0.0075 | 0.0363 | 5.04 | 0.0654 | 0.0054 | 0.0305 |
| MAT_1000 | Fixed machines and equipment | -3.72 | 0.0703 | 0.0148 | 0.0363 | -3.58 | 0.0654 | 0.0207 | 0.0446 |
| MAT_1100 | Conveying, transport and storage systems | -3.88 | 0.0078 | 0.0075 | 0.0363 | -2.19 | 0.0117 | 0.0054 | 0.0388 |
| MAT_1200 | Land vehicles | 15.98 | 0.0078 | 0.0075 | 0.0363 | 21.63 | 0.0010 | 0.0008 | 0.0202 |
| MAT_1300 | Other transport vehicles | 1.88 | 0.0703 | 0.0148 | 0.0363 | 1.48 | 0.0654 | 0.0100 | 0.0388 |
| MAT_1400 | Materials, objects, products, machine components, debris and dust | -8.32 | 0.0078 | 0.0075 | 0.0363 | -12.07 | 0.0010 | 0.0008 | 0.0202 |
| MAT_1500 | Chemical, explosive, radioactive and biological substances | 2.11 | 0.0703 | 0.0143 | 0.0363 | 3.04 | 0.5488 | 0.0488 | 0.0795 |
| MAT_1600 | Safety devices and equipment | -0.18 | 0.0703 | 0.6450 | 0.2408 | -0.21 | 0.0117 | 0.1493 | 0.0903 |
| MAT_1700 | Office, personal and sports equipment, weapons and appliances | -2.09 | 0.0078 | 0.0075 | 0.0363 | -1.71 | 0.2266 | 0.2110 | 0.1313 |
| MAT_1800 | Living organisms and human beings | 1.45 | 0.2891 | 0.2249 | 0.3426 | -0.49 | 1.0000 | 0.3224 | 0.5301 |
| MAT_1900 | Bulk waste | -0.20 | 0.0703 | 0.0161 | 0.0363 | -0.12 | 0.1094 | 0.5613 | 0.4585 |
| MAT_2000 | Physical phenomena and natural elements | 2.53 | 0.0703 | 0.0157 | 0.0363 | 1.07 | 0.5488 | 0.0343 | 0.0957 |
| MAT_9900 | Other material agents | -0.16 | 0.1250 | 0.8767 | 0.3359 | -0.30 | 0.7539 | 0.5965 | 0.8385 |

## S4F Cross-year change tests in the main samples, 2014 to 2024 (D_GE4 n=13 pairs, FAT n=9 pairs)

| Material agent | Category | D_GE4 median change (pp) | D_GE4 sign test p | D_GE4 permutation mean p | D_GE4 BH q | FAT median change (pp) | FAT sign test p | FAT permutation mean p | FAT BH q |
|---|---|---|---|---|---|---|---|---|---|
| MAT_0100 | Buildings and surfaces at ground level | 2.44 | 0.0034 | 0.0015 | 0.1088 | 2.09 | 0.1797 | 0.2941 | 0.9679 |
| MAT_0200 | Buildings and surfaces above ground level | 0.40 | 0.5811 | 0.3378 | 0.5454 | 0.43 | 0.2891 | 0.5208 | 0.9679 |
| MAT_0300 | Buildings and surfaces below ground level | 0.01 | 1.0000 | 0.9045 | 1.0000 | -1.07 | 0.5078 | 0.8174 | 1.0000 |
| MAT_0400 | Supply and distribution systems for materials | -0.04 | 0.0923 | 0.0371 | 0.2805 | 0.00 | 0.6875 | 0.4728 | 0.9679 |
| MAT_0500 | Motors and energy transmission and storage systems | -0.04 | 0.5811 | 0.1559 | 0.4256 | 0.00 | 1.0000 | 0.4325 | 0.9679 |
| MAT_0600 | Non-powered hand tools | 0.31 | 0.5811 | 0.5446 | 0.6361 | 0.00 | 1.0000 | 0.5603 | 1.0000 |
| MAT_0700 | Hand-held or hand-guided mechanical tools | -0.33 | 0.0923 | 0.1210 | 0.4256 | 0.00 | 1.0000 | 0.4338 | 0.9679 |
| MAT_0800 | Hand tools, power source unspecified | -0.06 | 0.7744 | 0.1473 | 0.4256 | 0.00 | — | — | 1.0000 |
| MAT_0900 | Portable or mobile machines and equipment | -0.04 | 0.5811 | 0.9940 | 1.0000 | 0.00 | 1.0000 | 0.9611 | 1.0000 |
| MAT_1000 | Fixed machines and equipment | -0.71 | 0.0225 | 0.0588 | 0.2805 | -0.21 | 1.0000 | 0.3502 | 0.9679 |
| MAT_1100 | Conveying, transport and storage systems | 0.66 | 0.2668 | 0.2468 | 0.2805 | 1.23 | 0.5078 | 0.8305 | 1.0000 |
| MAT_1200 | Land vehicles | -0.35 | 0.5811 | 0.3238 | 0.4256 | -5.77 | 0.0703 | 0.1384 | 0.9679 |
| MAT_1300 | Other transport vehicles | -0.11 | 0.5811 | 0.9857 | 0.4256 | -0.62 | 1.0000 | 0.5527 | 0.9679 |
| MAT_1400 | Materials, objects, products, machine components, debris and dust | -2.17 | 0.0225 | 0.0348 | 0.2805 | -0.79 | 1.0000 | 0.6454 | 1.0000 |
| MAT_1500 | Chemical, explosive, radioactive and biological substances | 0.03 | 1.0000 | 0.4646 | 1.0000 | -1.85 | 0.5078 | 0.2519 | 0.9679 |
| MAT_1600 | Safety devices and equipment | -0.00 | 1.0000 | 0.3819 | 0.6189 | 0.00 | 1.0000 | 1.0000 | 1.0000 |
| MAT_1700 | Office, personal and sports equipment, weapons and appliances | 0.24 | 0.0923 | 0.1027 | 0.2805 | 0.00 | 0.3750 | 0.1279 | 0.9679 |
| MAT_1800 | Living organisms and human beings | -0.17 | 1.0000 | 0.7882 | 1.0000 | 1.12 | 0.5078 | 0.2429 | 0.9679 |
| MAT_1900 | Bulk waste | -0.00 | 1.0000 | 0.4491 | 0.9633 | 0.00 | 1.0000 | 0.4993 | 0.9679 |
| MAT_2000 | Physical phenomena and natural elements | -0.10 | 0.0923 | 0.6076 | 0.4256 | 0.06 | 1.0000 | 0.9386 | 1.0000 |
| MAT_9900 | Other material agents | -0.12 | 0.7744 | 0.0372 | 0.2805 | 0.00 | 0.3750 | 0.5051 | 0.9679 |
