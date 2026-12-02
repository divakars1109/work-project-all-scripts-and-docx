# Task 3 independent verification

Run from `D:\D Drive\Nova Final Thesis-Project\project csv's and dataset\claudecode`. Data read-only from `D:\D Drive\Nova Final Thesis-Project\project csv's and dataset\Data_for_new_question`. Missing = empty string only.

| ID | expected | found | result |
|---|---|---|---|
| A1-rows | 436176 | 436176 | PASS |
| A1-diffs | 0 | 0 | PASS |
| B1-rows | 6000 | 6000 | PASS |
| B1-dups | 0 | 0 | PASS |
| B1-grid | 240 units x 2000-2024 | 240 units, missing 0, extra 0 | PASS |
| B2-direct rows | 5798 | 5798 | PASS |
| B2-diffs | 0 | 0 | PASS |
| B3-sum rows | 75 | 75 | PASS |
| B3-members_used = 2024 set | 0 mismatches | 0 | PASS |
| B3-gdp_mio_pps = sum members | 0 diffs (max diff 0) | 0 (max diff 2.91e-11) | PASS |
| B3-per-HAB within 0.1 | 0 diffs | 0 (max diff 0.0499) | PASS |
| B4-N per year | see brief (25 years) | all match | PASS |
| B4-complete 2010-2019 | 231 | 231 | PASS |
| B5-evaluated country-years | 648 | 648 | PASS |
| B5-pass within 0.05% | 648 of 648 | 648 of 648 | PASS |
| B5-skipped | 27 (BE 2000-02, FR 2000-13, RO 2002-11) | 27: [('BE', 3), ('FR', 14), ('RO', 10)] | PASS |
| B6-unused source codes | 0 | 0 [] | PASS |
| B6-codes used by >1 unit | 0 | 0 [] | PASS |
| B6-blank rows | 127 | 127 (both values blank: 127) | PASS |
| B6-recoverable blanks (any measure) | 0 | 94 ({'FRY5': 14, 'RO11': 10, 'RO12': 10, 'RO21': 10, 'RO22': 10, 'RO31': 10, 'RO32': 10, 'RO41': 10, 'RO42': 10}) | FAIL |
| B6-recoverable blanks (per-HAB only) | 0 | 0 | PASS |
| B7-large changes | BG34 2022, ES53 2020, IE05 2015 | [('BG34', 2022), ('ES53', 2020), ('IE05', 2015)] | PASS |
| C1-rows | 6240 | 6240 | PASS |
| C1-dups | 0 | 0 | PASS |
| C1-grid | 240 units x 2000-2025 | 240 units, missing 0, extra 0 | PASS |
| C2-direct rows | 5903 | 5903 | PASS |
| C2-sum rows | 54 | 54 | PASS |
| C2-direct diffs | 0 | 0 | PASS |
| C2-sum diffs | 0 | 0 | PASS |
| C3-filled rows | 9 rows, all 2011 | 9 rows, years [2011] | PASS |
| C3-mapping | 9 units as listed | {'EL51': 'EL11', 'EL52': 'EL12', 'EL53': 'EL13', 'EL54': 'EL21', 'EL61': 'EL14', 'EL62': 'EL22', 'EL63': 'EL23', 'EL64': 'EL24', 'EL65': 'EL25'} | PASS |
| C3-values = old code | 0 diffs | 0 | PASS |
| C3-plausibility <1% | all 9 below 1% | max 0.0051 | PASS |
| C4-pair identities 2014-2023 | 0 diffs (30 comparisons) | 0 | PASS |
| C5-N per year | 2000=211, 2005=218, 2010=223, 2013=229, 2014-2025=240 | all match | PASS |
| C5-complete 2010-2019 | 223 | 223 | PASS |
| C5-blank rows | 274 | 274 (population blank: 274) | PASS |
| C5-recoverable blanks | 0 | 0 | PASS |
| C6-complete but national total missing in source | 0 (informational) | [('NL', 2013)] | PASS |
| C6-evaluated country-years | 623 | 623 | PASS |
| C6-pass within 0.05% | 613 of 623 | 613 of 623 | PASS |
| C6-exceptions | RO 2003-2011 (9), MT 2000 (1) | 10: Counter({'RO': 9, 'MT': 1}) | PASS |
| D1-rows | 6480 | 6480 | PASS |
| D1-dups | 0 | 0 | PASS |
| D1-grid | 240 units x 1999-2025 | 240 units, missing 0, extra 0 | PASS |
| D2-direct rows | 6079 | 6079 | PASS |
| D2-rate and flag diffs | 0 | 0 | PASS |
| D3-merged rows | 61 | 61 | PASS |
| D3-weighted mean within 0.001 | 0 diffs | 0 (max diff 0.00005) | PASS |
| D4-source_level counts | NUTS2 6140, old_code_missing 140, no_data 200 | {'NUTS2': 6140, 'no_data': 200, 'old_code_missing': 140} | PASS |
| D4-NUTS2 rows with blank rate | 0 | 0 | PASS |
| D4-N per year (NUTS2) | 1999=200, 2005=219, 2010=227, 2014=237, 2016=240, 2021=239, 2025=240 | all match | PASS |
| D4-complete 2010-2019 | 227 | 227 | PASS |
| D4-complete 2014-2019 | 237 | 237 | PASS |
| D5-source_level of non-NUTS2 rows | 0 mismatches (340 rows) | 0 mismatches (340 rows) | PASS |
| D5-unused source codes | subset of HR04 HU10 IE01 IE02 LT00 SI01 SI02 | ['HR04', 'HU10', 'IE01', 'IE02', 'LT00', 'SI01', 'SI02'] | PASS |
| D6-flag b share 2005 / 2021 | >= 99% in both | {2005: '1.0000 (n=219)', 2021: '1.0000 (n=239)'} | PASS |
| D6-flag d only FR/ES from 2021 | 0 violations | 0 (d rows total 227, countries ['ES', 'FR'], from 2021) | PASS |
| E1-gdp units = region list | identical (240) | 240 units, only-file [], only-list [] | PASS |
| E1-pop units = region list | identical (240) | 240 units, only-file [], only-list [] | PASS |
| E1-emp units = region list | identical (240) | 240 units, only-file [], only-list [] | PASS |
| E2-all three, every year 2010-2019 | 211 | 211 | PASS |
| E2-all three, every year 2014-2019 | 237 | 237 | PASS |
| E2-all three, every year 2014-2024 | 236 | 236 | PASS |
| E3-corr ln(GDP) vs employment, 2019 | 0.58 +/- 0.02 | 0.5784 (n=240) | PASS |

**FINAL: 64 PASS / 1 FAIL**

## Failures

### B6-recoverable blanks (any measure)

Likely cause: source has MIO_PPS_EU27_2020 (but no PPS_EU27_2020_HAB) for these unit-years; the file leaves gdp_mio_pps blank

```
unit  year member set with source value measure
FRY5  2000                         FRY5     MIO
FRY5  2001                         FRY5     MIO
FRY5  2002                         FRY5     MIO
FRY5  2003                         FRY5     MIO
FRY5  2004                         FRY5     MIO
```

## Interpretation notes

- Recoverable = some allowed member set (own code, or either alternative set for NL31+NL33, PT16+PT18, PT17) has a source value for every member in that year (GDP: either measure).
- B7 years refer to the later year of the year-on-year change.
- B6 'used' codes = union of members_used in the GDP file and gdp_code_used in the region list.
- Direct copies compared with abs tolerance 1e-9; B3 MIO sum 1e-6, per-HAB 0.1; D3 0.001; B5/C6 0.05% relative.
