# Supplementary Table S3 Sensitivity to completeness threshold, FAT count threshold, denominator and EU27 aggregate

> Data source: stage 2 `results_stage2.json` (`sensitivity`). Completeness-threshold and FAT-count-threshold sensitivity concern 2024. The denominator comparison uses the 2024 main sample. EU27_2020 is the Eurostat official aggregate code, a population-weighted aggregation of reporting countries with completeness of only 35% to 56%, retained as an incomplete reference only.

## S3A Completeness threshold sensitivity, 2024

| Threshold | D_GE4 countries | D_GE4 MAT_0100 | D_GE4 MAT_1400 | D_GE4 MAT_1100 | D_GE4 MAT_0200 | D_GE4 MAT_0600 | FAT countries | FAT MAT_1200 | FAT MAT_0100 | FAT MAT_1400 | FAT MAT_0900 | FAT MAT_1800 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All valid (FAT also TOTAL >= 20) | 22 | 26.44 | 17.00 | 8.41 | 7.75 | 6.52 | 17 | 23.08 | 16.00 | 8.74 | 3.85 | 5.88 |
| 0.80 | 18 | 28.33 | 17.00 | 8.34 | 7.81 | 6.52 | 11 | 23.08 | 16.00 | 10.00 | 3.75 | 6.25 |
| 0.85 | 15 | 28.00 | 17.02 | 8.38 | 8.37 | 6.55 | 10 | 23.08 | 15.25 | 9.37 | 3.80 | 6.30 |
| 0.90 main sample | 13 | 28.00 | 17.80 | 8.38 | 8.42 | 6.55 | 10 | 23.08 | 15.25 | 9.37 | 3.80 | 6.30 |
| 0.95 | 8 | 28.33 | 16.55 | 8.41 | 8.07 | 5.10 | 8 | 23.08 | 15.25 | 8.22 | 5.28 | 6.33 |

Country lists under completeness thresholds, 2024:

| Threshold | Severity | Countries | Country list |
|---|---|---|---|
| All valid (FAT also TOTAL >= 20) | D_GE4 | 22 | AT, BG, CH, CY, CZ, EE, EL, ES, FI, FR, HR, HU, IE, IT, LT, LU, LV, PL, PT, RO, SI, SK |
| All valid (FAT also TOTAL >= 20) | FAT | 17 | AT, BG, CH, CZ, EL, ES, FI, FR, HR, HU, IT, LT, LV, PL, PT, RO, SK |
| 0.80 | D_GE4 | 18 | AT, BG, CY, CZ, EE, EL, ES, FI, HR, HU, IE, LT, LU, LV, PL, RO, SI, SK |
| 0.80 | FAT | 11 | AT, BG, CZ, EL, ES, HU, LT, LV, PL, PT, RO |
| 0.85 | D_GE4 | 15 | AT, BG, CY, CZ, EE, EL, ES, FI, HU, LU, LV, PL, RO, SI, SK |
| 0.85 | FAT | 10 | AT, BG, CZ, EL, ES, HU, LV, PL, PT, RO |
| 0.90 main sample | D_GE4 | 13 | AT, BG, CY, CZ, EE, ES, FI, HU, LU, LV, PL, RO, SI |
| 0.90 main sample | FAT | 10 | AT, BG, CZ, EL, ES, HU, LV, PL, PT, RO |
| 0.95 | D_GE4 | 8 | AT, BG, CY, FI, HU, LV, PL, RO |
| 0.95 | FAT | 8 | AT, BG, ES, HU, LV, PL, PT, RO |

## S3B FAT count threshold sensitivity, 2024

| FAT count threshold | FAT countries | Pairs | FAT MAT_1200 | FAT MAT_0100 | FAT MAT_1400 | FAT MAT_0900 | FAT MAT_1800 | Paired MAT_1200 | Paired MAT_1400 | Paired MAT_0100 | Paired MAT_0900 | Paired MAT_0600 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 13 | 11 | 23.08 | 16.67 | 8.74 | 6.80 | 6.35 | 16.97 | -9.34 | -11.20 | 5.64 | -6.48 |
| 10 | 12 | 10 | 23.08 | 15.25 | 9.37 | 5.32 | 6.30 | 17.71 | -8.32 | -11.80 | 5.41 | -6.84 |
| 20 | 10 | 8 | 23.08 | 15.25 | 9.37 | 3.80 | 6.30 | 15.98 | -8.32 | -12.17 | 4.29 | -6.04 |
| 30 | 9 | 7 | 23.08 | 13.84 | 10.00 | 3.75 | 6.35 | 15.00 | -7.30 | -15.07 | 3.40 | -6.48 |
| 50 | 9 | 7 | 23.08 | 13.84 | 10.00 | 3.75 | 6.35 | 15.00 | -7.30 | -15.07 | 3.40 | -6.48 |

Country and pair lists under FAT count thresholds:

| FAT count threshold | FAT country list | Pair list |
|---|---|---|
| 0 | AT, BG, CY, CZ, EE, EL, ES, HU, LV, PL, PT, RO, SI | AT, BG, CY, CZ, EE, ES, HU, LV, PL, RO, SI |
| 10 | AT, BG, CZ, EE, EL, ES, HU, LV, PL, PT, RO, SI | AT, BG, CZ, EE, ES, HU, LV, PL, RO, SI |
| 20 | AT, BG, CZ, EL, ES, HU, LV, PL, PT, RO | AT, BG, CZ, ES, HU, LV, PL, RO |
| 30 | AT, BG, CZ, EL, ES, HU, PL, PT, RO | AT, BG, CZ, ES, HU, PL, RO |
| 50 | AT, BG, CZ, EL, ES, HU, PL, PT, RO | AT, BG, CZ, ES, HU, PL, RO |

## S3C Denominator sensitivity, 2024 (sum21 versus official TOTAL)

2024 main-sample D_GE4 n=13, median sample completeness 95.61%. FAT n=10, median sample completeness 98.99%. The difference is the sum21-denominator value minus the TOTAL-denominator value, in percentage points.

| Material agent | Category | D_GE4 sum21 denominator (%) | D_GE4 TOTAL denominator (%) | D_GE4 difference (pp) | FAT sum21 denominator (%) | FAT TOTAL denominator (%) | FAT difference (pp) |
|---|---|---|---|---|---|---|---|
| MAT_0100 | Buildings and surfaces at ground level | 28.00 | 27.93 | 0.07 | 15.25 | 15.02 | 0.23 |
| MAT_0200 | Buildings and surfaces above ground level | 8.42 | 7.87 | 0.55 | 4.77 | 4.68 | 0.09 |
| MAT_0300 | Buildings and surfaces below ground level | 0.58 | 0.55 | 0.04 | 1.59 | 1.53 | 0.05 |
| MAT_0400 | Supply and distribution systems for materials | 0.57 | 0.56 | 0.01 | 0.38 | 0.37 | 0.00 |
| MAT_0500 | Motors and energy transmission and storage systems | 0.60 | 0.56 | 0.04 | 3.63 | 3.57 | 0.07 |
| MAT_0600 | Non-powered hand tools | 6.55 | 6.30 | 0.25 | 0.25 | 0.25 | 0.00 |
| MAT_0700 | Hand-held or hand-guided mechanical tools | 2.76 | 2.55 | 0.21 | 0.00 | 0.00 | 0.00 |
| MAT_0800 | Hand tools, power source unspecified | 0.58 | 0.57 | 0.00 | 0.00 | 0.00 | 0.00 |
| MAT_0900 | Portable or mobile machines and equipment | 1.06 | 1.00 | 0.07 | 3.80 | 3.69 | 0.10 |
| MAT_1000 | Fixed machines and equipment | 6.00 | 5.64 | 0.36 | 3.20 | 3.20 | 0.00 |
| MAT_1100 | Conveying, transport and storage systems | 8.38 | 8.22 | 0.16 | 5.64 | 5.46 | 0.18 |
| MAT_1200 | Land vehicles | 5.12 | 5.12 | 0.00 | 23.08 | 22.64 | 0.43 |
| MAT_1300 | Other transport vehicles | 0.47 | 0.45 | 0.02 | 1.64 | 1.63 | 0.02 |
| MAT_1400 | Materials, objects, products, machine components, debris and dust | 17.80 | 17.50 | 0.30 | 9.37 | 9.37 | 0.00 |
| MAT_1500 | Chemical, explosive, radioactive and biological substances | 1.77 | 1.69 | 0.08 | 3.46 | 3.46 | 0.00 |
| MAT_1600 | Safety devices and equipment | 0.23 | 0.23 | 0.01 | 0.00 | 0.00 | 0.00 |
| MAT_1700 | Office, personal and sports equipment, weapons and appliances | 3.09 | 2.86 | 0.23 | 0.00 | 0.00 | 0.00 |
| MAT_1800 | Living organisms and human beings | 5.27 | 5.27 | 0.00 | 6.30 | 5.98 | 0.32 |
| MAT_1900 | Bulk waste | 0.24 | 0.22 | 0.02 | 0.00 | 0.00 | 0.00 |
| MAT_2000 | Physical phenomena and natural elements | 0.36 | 0.33 | 0.03 | 3.86 | 3.76 | 0.10 |
| MAT_9900 | Other material agents | 0.46 | 0.43 | 0.03 | 0.00 | 0.00 | 0.00 |

## S3D EU27_2020 official aggregate reference

| Year | Severity | TOTAL | sum21 | Completeness (%) | Flags |
|---|---|---|---|---|---|
| 2014 | D_GE4 | 3,031,648 | 1,066,767 | 35.19 | None |
| 2014 | FAT | 3,562 | 2,000 | 56.15 | None |
| 2024 | D_GE4 | 2,780,969 | 1,036,003 | 37.25 | None |
| 2024 | FAT | 3,367 | 1,760 | 52.27 | None |

| Material agent | Category | 2014 D_GE4 (%) | 2014 FAT (%) | 2024 D_GE4 (%) | 2024 FAT (%) |
|---|---|---|---|---|---|
| MAT_0100 | Buildings and surfaces at ground level | 23.21 | 15.80 | 23.12 | 19.32 |
| MAT_0200 | Buildings and surfaces above ground level | 6.31 | 4.55 | 7.27 | 6.70 |
| MAT_0300 | Buildings and surfaces below ground level | 0.37 | 2.55 | 0.39 | 2.22 |
| MAT_0400 | Supply and distribution systems for materials | 0.63 | 0.50 | 0.84 | 1.14 |
| MAT_0500 | Motors and energy transmission and storage systems | 0.49 | 2.90 | 0.61 | 2.73 |
| MAT_0600 | Non-powered hand tools | 7.18 | 0.65 | 7.42 | 0.80 |
| MAT_0700 | Hand-held or hand-guided mechanical tools | 2.70 | 0.30 | 2.82 | 0.57 |
| MAT_0800 | Hand tools, power source unspecified | 0.85 | 0.05 | 0.99 | 0.06 |
| MAT_0900 | Portable or mobile machines and equipment | 1.55 | 6.65 | 1.69 | 6.19 |
| MAT_1000 | Fixed machines and equipment | 3.99 | 2.65 | 4.63 | 2.27 |
| MAT_1100 | Conveying, transport and storage systems | 7.53 | 4.90 | 9.00 | 5.80 |
| MAT_1200 | Land vehicles | 5.68 | 29.10 | 5.98 | 25.40 |
| MAT_1300 | Other transport vehicles | 0.59 | 2.70 | 0.38 | 1.82 |
| MAT_1400 | Materials, objects, products, machine components, debris and dust | 22.32 | 8.20 | 20.79 | 10.40 |
| MAT_1500 | Chemical, explosive, radioactive and biological substances | 1.29 | 5.95 | 1.36 | 3.24 |
| MAT_1600 | Safety devices and equipment | 0.30 | 0.15 | 0.23 | 0.11 |
| MAT_1700 | Office, personal and sports equipment, weapons and appliances | 3.19 | 0.75 | 3.07 | 0.40 |
| MAT_1800 | Living organisms and human beings | 7.38 | 6.00 | 7.03 | 6.70 |
| MAT_1900 | Bulk waste | 0.43 | 0.40 | 0.33 | 0.23 |
| MAT_2000 | Physical phenomena and natural elements | 0.64 | 3.05 | 0.73 | 3.41 |
| MAT_9900 | Other material agents | 3.37 | 2.20 | 1.32 | 0.51 |
