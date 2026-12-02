# Eurostat download log

Generated: 2026-10-06 12:14:57 +0100  
Script: `download_eurostat.py` (re-runnable)  
No filtering by geography, unit or year. No value or code changed; region codes are NOT converted to another NUTS version.

## isoc_r_iuse_i - Individuals - internet use by NUTS 2 regions

### Download
- Method used: a) SDMX-CSV
- Source URL: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/isoc_r_iuse_i?format=SDMX-CSV
- Download time: 2026-10-06 12:14:57 +0100
- Raw file: `raw_original\isoc_r_iuse_i.sdmx.csv` (5,268,429 bytes)
- Output file: `isoc_r_iuse_i.csv` (2,346,792 bytes, UTF-8 no BOM)
- Output rows (excl. header): **66,400**
- Output columns (8): freq, indic_is, unit, geo, time, value, flag, conf_status
- Dimension columns: freq, indic_is, unit, geo
- Raw data rows: 66,400 -> output rows 66,400 (match)
- Note: Dropped metadata columns: ['DATAFLOW', 'LAST UPDATE']
- Note: Column conf_status kept as delivered (82 non-empty).

### Years covered
- Range: **2006-2025** (20 distinct years)
- Years missing inside overall range: none

### Year gaps per dimension
Years of the overall range that have NO non-missing observation for a given dimension value (all other dimensions pooled). Rows with an empty value do not count as present.

**freq**
| value | span | n years | missing years in range |
|---|---|---|---|
| A | 2006-2025 | 20 | none |

**indic_is**
| value | span | n years | missing years in range |
|---|---|---|---|
| I_IDAY | 2006-2025 | 20 | none |
| I_ILT12 | 2006-2025 | 20 | none |
| I_IU3 | 2006-2025 | 20 | none |
| I_IUBK | 2006-2025 | 20 | none |
| I_IUCPP | 2013-2025 | 9 | [2006, 2007, 2008, 2009, 2010, 2011, 2012, 2014, 2016, 2018, 2020] |
| I_IUSE | 2006-2025 | 20 | none |
| I_IUSELL | 2006-2025 | 20 | none |
| I_IUSNET | 2011-2025 | 14 | [2006, 2007, 2008, 2009, 2010, 2012] |
| I_IUX | 2006-2025 | 20 | none |

**unit**
| value | span | n years | missing years in range |
|---|---|---|---|
| PC_IND | 2006-2025 | 20 | none |
| PC_IND_IU3 | 2006-2025 | 20 | none |

**Series with internal gaps** (missing year(s) between a series' own first and last non-missing year): 1590 of 5737 series.
| series (freq, indic_is, unit, geo) | missing years |
|---|---|
| A, I_IDAY, PC_IND, AT11 | [2015] |
| A, I_IDAY, PC_IND, AT12 | [2015] |
| A, I_IDAY, PC_IND, AT13 | [2015] |
| A, I_IDAY, PC_IND, AT21 | [2015] |
| A, I_IDAY, PC_IND, AT22 | [2015] |
| A, I_IDAY, PC_IND, AT31 | [2015] |
| A, I_IDAY, PC_IND, AT32 | [2015] |
| A, I_IDAY, PC_IND, AT33 | [2015] |
| A, I_IDAY, PC_IND, AT34 | [2015] |
| A, I_IDAY, PC_IND, BA | [2022] |
| A, I_IDAY, PC_IND, CH | [2015, 2016, 2018, 2020, 2022, 2024] |
| A, I_IDAY, PC_IND, CH0 | [2015, 2016, 2018, 2020, 2022, 2024] |
| A, I_IDAY, PC_IND, CH01 | [2015, 2016, 2018, 2020, 2022, 2024] |
| A, I_IDAY, PC_IND, CH02 | [2015, 2016, 2018, 2020, 2022, 2024] |
| A, I_IDAY, PC_IND, CH03 | [2015, 2016, 2018, 2020, 2022, 2024] |
| A, I_IDAY, PC_IND, CH04 | [2015, 2016, 2018, 2020, 2022, 2024] |
| A, I_IDAY, PC_IND, CH05 | [2015, 2016, 2018, 2020, 2022, 2024] |
| A, I_IDAY, PC_IND, CH06 | [2015, 2016, 2018, 2020, 2022, 2024] |
| A, I_IDAY, PC_IND, CH07 | [2015, 2016, 2018, 2020, 2022, 2024] |
| A, I_IDAY, PC_IND, FR | [2020] |
| A, I_IDAY, PC_IND, FR1 | [2020] |
| A, I_IDAY, PC_IND, FR10 | [2020] |
| A, I_IDAY, PC_IND, FRB | [2020] |
| A, I_IDAY, PC_IND, FRB0 | [2020] |
| A, I_IDAY, PC_IND, FRC | [2020] |
... and 1565 more series.

### Distinct geo codes by length
| length | meaning | distinct codes |
|---|---|---|
| 2 | country | 38 |
| 3 | NUTS1 | 127 |
| 4 | NUTS2 | 226 |
| other | other length | 0 |
- Other-length codes: none
- Total distinct geo codes: 391

### NUTS2 (4-character) coverage per country
Country = first 2 characters of geo. Aggregate-looking codes (none) are excluded from this table.

| country | 2-char codes | 3-char (NUTS1) | 4-char (NUTS2) | NUTS2 rows | NUTS2 rows with value | has NUTS2 rows? |
|---|---|---|---|---|---|---|
| AL | 1 | 0 | 0 | 0 | 0 | **NO** |
| AT | 1 | 3 | 9 | 1710 | 1707 | yes |
| BA | 1 | 0 | 0 | 0 | 0 | **NO** |
| BE | 1 | 3 | 11 | 2211 | 2207 | yes |
| BG | 1 | 2 | 6 | 1206 | 1206 | yes |
| CH | 1 | 1 | 7 | 560 | 554 | yes |
| CY | 1 | 1 | 1 | 200 | 200 | yes |
| CZ | 1 | 1 | 8 | 1600 | 1600 | yes |
| DE | 1 | 16 | 0 | 0 | 0 | **NO** |
| DK | 1 | 1 | 5 | 995 | 995 | yes |
| EE | 1 | 1 | 1 | 201 | 201 | yes |
| EL | 1 | 6 | 0 | 0 | 0 | **NO** |
| ES | 1 | 7 | 19 | 3838 | 3830 | yes |
| FI | 1 | 2 | 5 | 771 | 767 | yes |
| FR | 1 | 14 | 26 | 3718 | 3638 | yes |
| HR | 1 | 1 | 4 | 467 | 467 | yes |
| HU | 1 | 3 | 9 | 1497 | 1496 | yes |
| IE | 1 | 1 | 5 | 506 | 503 | yes |
| IS | 1 | 1 | 1 | 69 | 69 | yes |
| IT | 1 | 5 | 21 | 4221 | 4221 | yes |
| LT | 1 | 1 | 3 | 303 | 303 | yes |
| LU | 1 | 1 | 1 | 201 | 201 | yes |
| LV | 1 | 1 | 1 | 197 | 197 | yes |
| ME | 1 | 1 | 0 | 0 | 0 | **NO** |
| MK | 1 | 1 | 1 | 121 | 121 | yes |
| MT | 1 | 1 | 1 | 199 | 199 | yes |
| NL | 1 | 4 | 14 | 2436 | 2429 | yes |
| NO | 1 | 1 | 10 | 1356 | 1352 | yes |
| PL | 1 | 9 | 17 | 663 | 663 | yes |
| PT | 1 | 3 | 12 | 1466 | 1466 | yes |
| RO | 1 | 4 | 8 | 1608 | 1608 | yes |
| RS | 1 | 2 | 4 | 364 | 362 | yes |
| SE | 1 | 3 | 8 | 1576 | 1568 | yes |
| SI | 1 | 1 | 4 | 316 | 316 | yes |
| SK | 1 | 1 | 4 | 812 | 811 | yes |
| TR | 1 | 12 | 0 | 0 | 0 | **NO** |
| UK | 1 | 12 | 0 | 0 | 0 | **NO** |
| XK | 1 | 0 | 0 | 0 | 0 | **NO** |

**Countries with NO 4-character (NUTS2) rows (8):** AL (country only), BA (country only), DE (country+NUTS1), EL (country+NUTS1), ME (country+NUTS1), TR (country+NUTS1), UK (country+NUTS1), XK (country only)

**Countries with NUTS2 rows but no non-missing NUTS2 value:** none

### Non-standard geo codes and possible older NUTS versions
Listed only - nothing was changed. The checks are heuristics: no NUTS version lookup table is used, so a code from an older NUTS version that happens to still exist in a later one cannot be detected here.
- Aggregate-looking or non-standard-format codes (0): none
- Codes ending in Z (extra-regio / unknown region): none
- 5-character codes (NUTS3 style): none
- NUTS1/NUTS2-style codes whose non-missing observations start later or stop earlier than the rest of their own country (possible NUTS-version change, or just a late/early/dropped region): 129
| geo | first year with value | last year with value | country span (all regions) |
|---|---|---|---|
| CZ0 | 2009 | 2025 | 2007-2025 |
| DE4 | 2008 | 2025 | 2006-2025 |
| DE8 | 2008 | 2025 | 2006-2025 |
| DED | 2008 | 2025 | 2006-2025 |
| DEE | 2008 | 2025 | 2006-2025 |
| DEG | 2008 | 2025 | 2006-2025 |
| EL1 | 2008 | 2011 | 2008-2025 |
| EL2 | 2008 | 2011 | 2008-2025 |
| EL5 | 2012 | 2025 | 2008-2025 |
| EL6 | 2012 | 2025 | 2008-2025 |
| FI1B | 2012 | 2025 | 2006-2025 |
| FI1C | 2012 | 2025 | 2006-2025 |
| FI2 | 2007 | 2007 | 2006-2025 |
| FI20 | 2007 | 2007 | 2006-2025 |
| FR10 | 2014 | 2025 | 2008-2025 |
| FRB | 2014 | 2025 | 2008-2025 |
| FRB0 | 2014 | 2025 | 2008-2025 |
| FRC | 2014 | 2025 | 2008-2025 |
| FRC1 | 2014 | 2025 | 2008-2025 |
| FRC2 | 2014 | 2025 | 2008-2025 |
| FRD | 2014 | 2025 | 2008-2025 |
| FRD1 | 2014 | 2025 | 2008-2025 |
| FRD2 | 2014 | 2025 | 2008-2025 |
| FRE | 2014 | 2025 | 2008-2025 |
| FRE1 | 2014 | 2025 | 2008-2025 |
| FRE2 | 2014 | 2025 | 2008-2025 |
| FRF | 2014 | 2025 | 2008-2025 |
| FRF1 | 2014 | 2025 | 2008-2025 |
| FRF2 | 2014 | 2025 | 2008-2025 |
| FRF3 | 2014 | 2025 | 2008-2025 |
| FRG | 2014 | 2025 | 2008-2025 |
| FRG0 | 2014 | 2025 | 2008-2025 |
| FRH | 2014 | 2025 | 2008-2025 |
| FRH0 | 2014 | 2025 | 2008-2025 |
| FRI | 2014 | 2025 | 2008-2025 |
| FRI1 | 2014 | 2025 | 2008-2025 |
| FRI2 | 2014 | 2025 | 2008-2025 |
| FRI3 | 2014 | 2025 | 2008-2025 |
| FRJ | 2014 | 2025 | 2008-2025 |
| FRJ1 | 2014 | 2025 | 2008-2025 |
| FRJ2 | 2014 | 2025 | 2008-2025 |
| FRK1 | 2014 | 2025 | 2008-2025 |
| FRK2 | 2014 | 2025 | 2008-2025 |
| FRL | 2014 | 2025 | 2008-2025 |
| FRL0 | 2014 | 2025 | 2008-2025 |
| FRM | 2014 | 2025 | 2008-2025 |
| FRM0 | 2014 | 2025 | 2008-2025 |
| FRY | 2015 | 2025 | 2008-2025 |
| FRY1 | 2015 | 2025 | 2008-2025 |
| FRY2 | 2015 | 2025 | 2008-2025 |
| FRY3 | 2015 | 2025 | 2008-2025 |
| FRY4 | 2015 | 2025 | 2008-2025 |
| HR04 | 2008 | 2020 | 2008-2025 |
| HR05 | 2021 | 2025 | 2008-2025 |
| HR06 | 2021 | 2025 | 2008-2025 |
| HU10 | 2008 | 2017 | 2008-2025 |
| HU11 | 2018 | 2025 | 2008-2025 |
| HU12 | 2018 | 2025 | 2008-2025 |
| IE01 | 2008 | 2017 | 2008-2025 |
| IE02 | 2008 | 2017 | 2008-2025 |
| IE04 | 2018 | 2025 | 2008-2025 |
| IE05 | 2018 | 2025 | 2008-2025 |
| IE06 | 2018 | 2025 | 2008-2025 |
| ITH5 | 2012 | 2025 | 2006-2025 |
| ITI3 | 2012 | 2025 | 2006-2025 |
| LT00 | 2009 | 2017 | 2009-2025 |
| LT01 | 2018 | 2025 | 2009-2025 |
| LT02 | 2018 | 2025 | 2009-2025 |
| LV00 | 2010 | 2025 | 2009-2025 |
| MK00 | 2009 | 2020 | 2009-2025 |
| NL31 | 2006 | 2023 | 2006-2025 |
| NL33 | 2006 | 2023 | 2006-2025 |
| NL35 | 2024 | 2025 | 2006-2025 |
| NL36 | 2024 | 2025 | 2006-2025 |
| NO0 | 2009 | 2025 | 2006-2025 |
| NO01 | 2006 | 2020 | 2006-2025 |
| NO03 | 2006 | 2020 | 2006-2025 |
| NO04 | 2006 | 2020 | 2006-2025 |
| NO05 | 2006 | 2020 | 2006-2025 |
| NO08 | 2021 | 2025 | 2006-2025 |
| NO09 | 2021 | 2025 | 2006-2025 |
| NO0A | 2021 | 2025 | 2006-2025 |
| PL1 | 2007 | 2017 | 2007-2025 |
| PL21 | 2023 | 2025 | 2007-2025 |
| PL22 | 2023 | 2025 | 2007-2025 |
| PL3 | 2007 | 2017 | 2007-2025 |
| PL41 | 2023 | 2025 | 2007-2025 |
| PL42 | 2023 | 2025 | 2007-2025 |
| PL43 | 2023 | 2025 | 2007-2025 |
| PL51 | 2023 | 2025 | 2007-2025 |
| PL52 | 2023 | 2025 | 2007-2025 |
| PL61 | 2023 | 2025 | 2007-2025 |
| PL62 | 2023 | 2025 | 2007-2025 |
| PL63 | 2023 | 2025 | 2007-2025 |
| PL7 | 2018 | 2025 | 2007-2025 |
| PL71 | 2023 | 2025 | 2007-2025 |
| PL72 | 2023 | 2025 | 2007-2025 |
| PL8 | 2018 | 2025 | 2007-2025 |
| PL81 | 2023 | 2025 | 2007-2025 |
| PL82 | 2023 | 2025 | 2007-2025 |
| PL84 | 2023 | 2025 | 2007-2025 |
| PL9 | 2018 | 2025 | 2007-2025 |
| PL91 | 2023 | 2025 | 2007-2025 |
| PL92 | 2023 | 2025 | 2007-2025 |
| PT1 | 2008 | 2025 | 2007-2025 |
| PT16 | 2007 | 2023 | 2007-2025 |
| PT17 | 2007 | 2023 | 2007-2025 |
| PT18 | 2007 | 2023 | 2007-2025 |
| PT19 | 2024 | 2025 | 2007-2025 |
| PT1A | 2024 | 2025 | 2007-2025 |
| PT1B | 2024 | 2025 | 2007-2025 |
| PT1C | 2024 | 2025 | 2007-2025 |
| PT1D | 2024 | 2025 | 2007-2025 |
| PT2 | 2008 | 2025 | 2007-2025 |
| PT3 | 2008 | 2025 | 2007-2025 |
| SE11 | 2009 | 2025 | 2008-2025 |
| SE12 | 2009 | 2025 | 2008-2025 |
| SE21 | 2009 | 2025 | 2008-2025 |
| SE22 | 2009 | 2025 | 2008-2025 |
| SE23 | 2009 | 2025 | 2008-2025 |
| SE31 | 2009 | 2025 | 2008-2025 |
| SE32 | 2009 | 2025 | 2008-2025 |
| SE33 | 2009 | 2025 | 2008-2025 |
| SI01 | 2014 | 2014 | 2008-2025 |
| SI02 | 2014 | 2014 | 2008-2025 |
| SI03 | 2015 | 2025 | 2008-2025 |
| SI04 | 2015 | 2025 | 2008-2025 |
| SK0 | 2009 | 2025 | 2006-2025 |
| UKN | 2006 | 2019 | 2006-2020 |
- NUTS1/NUTS2-style codes with no non-missing value at all: none

### Rows with missing values, by flag
- Rows with missing (empty) value: **228** of 66400 (0.3%)
| flag | missing rows |
|---|---|
| u | 146 |
| (no flag) | 82 |

Flags on rows WITH a value:
| flag | rows |
|---|---|
| (no flag) | 64174 |
| b | 976 |
| u | 937 |
| bu | 85 |

Missing rows by conf_status (extra column delivered by Eurostat):
| conf_status | missing rows |
|---|---|
| (none) | 146 |
| C | 82 |

conf_status over ALL rows:
| conf_status | rows |
|---|---|
| (none) | 66318 |
| C | 82 |
- Non-empty values that do not parse as numbers: 0
- Duplicate rows on all dimensions + time: 0

## isoc_r_broad_h - Households with broadband access, by regions

### Download
- Method used: a) SDMX-CSV
- Source URL: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/isoc_r_broad_h?format=SDMX-CSV
- Download time: 2026-10-06 12:15:02 +0100
- Raw file: `raw_original\isoc_r_broad_h.sdmx.csv` (656,435 bytes)
- Output file: `isoc_r_broad_h.csv` (251,398 bytes, UTF-8 no BOM)
- Output rows (excl. header): **9,000**
- Output columns (7): freq, unit, geo, time, value, flag, conf_status
- Dimension columns: freq, unit, geo
- Raw data rows: 9,000 -> output rows 9,000 (match)
- Note: Dropped metadata columns: ['DATAFLOW', 'LAST UPDATE']
- Note: Column conf_status kept as delivered (0 non-empty).

### Years covered
- Range: **2006-2021** (16 distinct years)
- Years missing inside overall range: none

### Year gaps per dimension
Years of the overall range that have NO non-missing observation for a given dimension value (all other dimensions pooled). Rows with an empty value do not count as present.

**freq**
| value | span | n years | missing years in range |
|---|---|---|---|
| A | 2006-2021 | 16 | none |

**unit**
| value | span | n years | missing years in range |
|---|---|---|---|
| PC_HH | 2006-2021 | 16 | none |
| PC_HH_IACC | 2006-2021 | 16 | none |

**Series with internal gaps** (missing year(s) between a series' own first and last non-missing year): 240 of 722 series.
| series (freq, unit, geo) | missing years |
|---|---|
| A, PC_HH, AT11 | [2007, 2015] |
| A, PC_HH, AT12 | [2015] |
| A, PC_HH, AT13 | [2015] |
| A, PC_HH, AT21 | [2015] |
| A, PC_HH, AT22 | [2015] |
| A, PC_HH, AT31 | [2015] |
| A, PC_HH, AT32 | [2015] |
| A, PC_HH, AT33 | [2015] |
| A, PC_HH, AT34 | [2015] |
| A, PC_HH, CH | [2015, 2016, 2018, 2020] |
| A, PC_HH, CH0 | [2015, 2016, 2018, 2020] |
| A, PC_HH, CH01 | [2015, 2016, 2018, 2020] |
| A, PC_HH, CH02 | [2015, 2016, 2018, 2020] |
| A, PC_HH, CH03 | [2015, 2016, 2018, 2020] |
| A, PC_HH, CH04 | [2015, 2016, 2018, 2020] |
| A, PC_HH, CH05 | [2015, 2016, 2018, 2020] |
| A, PC_HH, CH06 | [2015, 2016, 2018, 2020] |
| A, PC_HH, CH07 | [2015, 2016, 2018, 2020] |
| A, PC_HH, CZ01 | [2009] |
| A, PC_HH, CZ02 | [2009] |
| A, PC_HH, CZ03 | [2009] |
| A, PC_HH, CZ04 | [2009] |
| A, PC_HH, CZ05 | [2009] |
| A, PC_HH, CZ06 | [2009] |
| A, PC_HH, CZ07 | [2009] |
... and 215 more series.

### Distinct geo codes by length
| length | meaning | distinct codes |
|---|---|---|
| 2 | country | 38 |
| 3 | NUTS1 | 126 |
| 4 | NUTS2 | 197 |
| other | other length | 0 |
- Other-length codes: none
- Total distinct geo codes: 361

### NUTS2 (4-character) coverage per country
Country = first 2 characters of geo. Aggregate-looking codes (none) are excluded from this table.

| country | 2-char codes | 3-char (NUTS1) | 4-char (NUTS2) | NUTS2 rows | NUTS2 rows with value | has NUTS2 rows? |
|---|---|---|---|---|---|---|
| AL | 1 | 0 | 0 | 0 | 0 | **NO** |
| AT | 1 | 3 | 9 | 270 | 268 | yes |
| BA | 1 | 0 | 0 | 0 | 0 | **NO** |
| BE | 1 | 3 | 11 | 308 | 308 | yes |
| BG | 1 | 2 | 6 | 168 | 168 | yes |
| CH | 1 | 1 | 7 | 56 | 56 | yes |
| CY | 1 | 1 | 1 | 28 | 28 | yes |
| CZ | 1 | 1 | 8 | 224 | 224 | yes |
| DE | 1 | 16 | 0 | 0 | 0 | **NO** |
| DK | 1 | 1 | 5 | 140 | 140 | yes |
| EE | 1 | 1 | 1 | 28 | 28 | yes |
| EL | 1 | 6 | 0 | 0 | 0 | **NO** |
| ES | 1 | 7 | 19 | 570 | 570 | yes |
| FI | 1 | 2 | 5 | 106 | 106 | yes |
| FR | 1 | 14 | 26 | 356 | 355 | yes |
| HR | 1 | 1 | 2 | 54 | 54 | yes |
| HU | 1 | 3 | 9 | 190 | 190 | yes |
| IE | 1 | 1 | 5 | 64 | 64 | yes |
| IS | 1 | 1 | 1 | 12 | 12 | yes |
| IT | 1 | 5 | 21 | 648 | 648 | yes |
| LT | 1 | 1 | 3 | 34 | 34 | yes |
| LU | 1 | 1 | 1 | 28 | 28 | yes |
| LV | 1 | 1 | 1 | 24 | 24 | yes |
| ME | 1 | 0 | 0 | 0 | 0 | **NO** |
| MK | 1 | 1 | 1 | 22 | 22 | yes |
| MT | 1 | 1 | 1 | 26 | 26 | yes |
| NL | 1 | 4 | 12 | 384 | 384 | yes |
| NO | 1 | 1 | 7 | 216 | 216 | yes |
| PL | 1 | 9 | 0 | 0 | 0 | **NO** |
| PT | 1 | 3 | 7 | 210 | 210 | yes |
| RO | 1 | 4 | 8 | 216 | 216 | yes |
| RS | 1 | 2 | 4 | 24 | 24 | yes |
| SE | 1 | 3 | 8 | 208 | 192 | yes |
| SI | 1 | 1 | 4 | 32 | 32 | yes |
| SK | 1 | 1 | 4 | 120 | 120 | yes |
| TR | 1 | 12 | 0 | 0 | 0 | **NO** |
| UK | 1 | 12 | 0 | 0 | 0 | **NO** |
| XK | 1 | 0 | 0 | 0 | 0 | **NO** |

**Countries with NO 4-character (NUTS2) rows (9):** AL (country only), BA (country only), DE (country+NUTS1), EL (country+NUTS1), ME (country only), PL (country+NUTS1), TR (country+NUTS1), UK (country+NUTS1), XK (country only)

**Countries with NUTS2 rows but no non-missing NUTS2 value:** none

### Non-standard geo codes and possible older NUTS versions
Listed only - nothing was changed. The checks are heuristics: no NUTS version lookup table is used, so a code from an older NUTS version that happens to still exist in a later one cannot be detected here.
- Aggregate-looking or non-standard-format codes (0): none
- Codes ending in Z (extra-regio / unknown region): none
- 5-character codes (NUTS3 style): none
- NUTS1/NUTS2-style codes whose non-missing observations start later or stop earlier than the rest of their own country (possible NUTS-version change, or just a late/early/dropped region): 95
| geo | first year with value | last year with value | country span (all regions) |
|---|---|---|---|
| CZ0 | 2009 | 2021 | 2007-2021 |
| DE4 | 2008 | 2021 | 2006-2021 |
| DE5 | 2011 | 2021 | 2006-2021 |
| DE8 | 2008 | 2021 | 2006-2021 |
| DED | 2008 | 2021 | 2006-2021 |
| DEE | 2008 | 2021 | 2006-2021 |
| DEG | 2008 | 2021 | 2006-2021 |
| EL1 | 2008 | 2011 | 2008-2021 |
| EL2 | 2008 | 2011 | 2008-2021 |
| EL5 | 2012 | 2021 | 2008-2021 |
| EL6 | 2012 | 2021 | 2008-2021 |
| FI1B | 2012 | 2021 | 2006-2021 |
| FI1C | 2012 | 2021 | 2006-2021 |
| FI2 | 2007 | 2007 | 2006-2021 |
| FI20 | 2007 | 2007 | 2006-2021 |
| FR10 | 2014 | 2021 | 2008-2021 |
| FRB | 2014 | 2021 | 2008-2021 |
| FRB0 | 2014 | 2021 | 2008-2021 |
| FRC | 2014 | 2021 | 2008-2021 |
| FRC1 | 2014 | 2021 | 2008-2021 |
| FRC2 | 2014 | 2021 | 2008-2021 |
| FRD | 2014 | 2021 | 2008-2021 |
| FRD1 | 2014 | 2021 | 2008-2021 |
| FRD2 | 2014 | 2021 | 2008-2021 |
| FRE | 2014 | 2021 | 2008-2021 |
| FRE1 | 2014 | 2021 | 2008-2021 |
| FRE2 | 2014 | 2021 | 2008-2021 |
| FRF | 2014 | 2021 | 2008-2021 |
| FRF1 | 2014 | 2021 | 2008-2021 |
| FRF2 | 2014 | 2021 | 2008-2021 |
| FRF3 | 2014 | 2021 | 2008-2021 |
| FRG | 2014 | 2021 | 2008-2021 |
| FRG0 | 2014 | 2021 | 2008-2021 |
| FRH | 2014 | 2021 | 2008-2021 |
| FRH0 | 2014 | 2021 | 2008-2021 |
| FRI | 2014 | 2021 | 2008-2021 |
| FRI1 | 2014 | 2021 | 2008-2021 |
| FRI2 | 2014 | 2021 | 2008-2021 |
| FRI3 | 2014 | 2021 | 2008-2021 |
| FRJ | 2014 | 2021 | 2008-2021 |
| FRJ1 | 2014 | 2021 | 2008-2021 |
| FRJ2 | 2014 | 2021 | 2008-2021 |
| FRK1 | 2014 | 2021 | 2008-2021 |
| FRK2 | 2014 | 2021 | 2008-2021 |
| FRL | 2014 | 2021 | 2008-2021 |
| FRL0 | 2014 | 2021 | 2008-2021 |
| FRM | 2014 | 2021 | 2008-2021 |
| FRM0 | 2014 | 2021 | 2008-2021 |
| FRY | 2015 | 2021 | 2008-2021 |
| FRY1 | 2015 | 2021 | 2008-2021 |
| FRY2 | 2015 | 2021 | 2008-2021 |
| FRY3 | 2015 | 2021 | 2008-2021 |
| FRY4 | 2015 | 2021 | 2008-2021 |
| HR04 | 2008 | 2020 | 2008-2021 |
| HU10 | 2008 | 2017 | 2008-2021 |
| HU11 | 2018 | 2021 | 2008-2021 |
| HU12 | 2018 | 2021 | 2008-2021 |
| IE01 | 2008 | 2017 | 2008-2021 |
| IE02 | 2008 | 2017 | 2008-2021 |
| IE04 | 2018 | 2021 | 2008-2021 |
| IE05 | 2018 | 2021 | 2008-2021 |
| IE06 | 2018 | 2021 | 2008-2021 |
| ITH5 | 2012 | 2021 | 2006-2021 |
| ITI3 | 2012 | 2021 | 2006-2021 |
| LT00 | 2009 | 2017 | 2009-2021 |
| LT01 | 2018 | 2021 | 2009-2021 |
| LT02 | 2018 | 2021 | 2009-2021 |
| LV00 | 2010 | 2021 | 2009-2021 |
| MK00 | 2009 | 2020 | 2009-2021 |
| NO0 | 2009 | 2021 | 2006-2021 |
| NO01 | 2006 | 2020 | 2006-2021 |
| NO03 | 2006 | 2020 | 2006-2021 |
| NO04 | 2006 | 2020 | 2006-2021 |
| NO05 | 2006 | 2020 | 2006-2021 |
| PL1 | 2007 | 2017 | 2007-2021 |
| PL3 | 2007 | 2017 | 2007-2021 |
| PL7 | 2018 | 2021 | 2007-2021 |
| PL8 | 2018 | 2021 | 2007-2021 |
| PL9 | 2018 | 2021 | 2007-2021 |
| PT1 | 2008 | 2021 | 2007-2021 |
| PT2 | 2008 | 2021 | 2007-2021 |
| PT3 | 2008 | 2021 | 2007-2021 |
| SE11 | 2009 | 2021 | 2008-2021 |
| SE12 | 2009 | 2021 | 2008-2021 |
| SE21 | 2009 | 2021 | 2008-2021 |
| SE22 | 2009 | 2021 | 2008-2021 |
| SE23 | 2009 | 2021 | 2008-2021 |
| SE31 | 2009 | 2021 | 2008-2021 |
| SE32 | 2009 | 2021 | 2008-2021 |
| SE33 | 2009 | 2021 | 2008-2021 |
| SI01 | 2014 | 2014 | 2008-2021 |
| SI02 | 2014 | 2014 | 2008-2021 |
| SI03 | 2015 | 2021 | 2008-2021 |
| SI04 | 2015 | 2021 | 2008-2021 |
| SK0 | 2009 | 2021 | 2006-2021 |
- NUTS1/NUTS2-style codes with no non-missing value at all: none

### Rows with missing values, by flag
- Rows with missing (empty) value: **116** of 9000 (1.3%)
| flag | missing rows |
|---|---|
| u | 116 |

Flags on rows WITH a value:
| flag | rows |
|---|---|
| (no flag) | 8675 |
| b | 172 |
| u | 35 |
| bu | 2 |

Missing rows by conf_status (extra column delivered by Eurostat):
| conf_status | missing rows |
|---|---|
| (none) | 116 |

conf_status over ALL rows:
| conf_status | rows |
|---|---|
| (none) | 9000 |
- Non-empty values that do not parse as numbers: 0
- Duplicate rows on all dimensions + time: 0

