# Task 4 independent verification

Data read-only from `D:\D Drive\Nova Final Thesis-Project\project csv's and dataset\Data_for_new_question`. Source values read from the untouched SDMX file; keys from `data/keys`. Missing = empty string only.

| ID | expected | found | result |
|---|---|---|---|
| A1-raw csv rows | 121160 (= original) | 121160 | PASS |
| A1-cell diffs raw csv vs original | 0 | 0 | PASS |
| A2-dimensions fixed | sex T, isced11 TOTAL, unit PC, freq A | ['T'], ['TOTAL'], ['PC'], ['A'] | PASS |
| A3-age groups offered | Y15-24 Y15-29 Y15-74 Y20-64 Y25-34 Y35-44 Y45-54 Y55-64 Y_GE15 Y_GE25 (no Y15-64) | ['Y15-24', 'Y15-29', 'Y15-74', 'Y20-64', 'Y25-34', 'Y35-44', 'Y45-54', 'Y55-64', 'Y_GE15', 'Y_GE25'] | PASS |
| A4-years | 1999-2025 | 1999-2025 (27) | PASS |
| A5-duplicates in original | 0 | 0 | PASS |
| B1-Y15-74 columns | analysis_unit,country_code,year,unemployment_rate,flag,source_level,merge_method,members_used | analysis_unit,country_code,year,unemployment_rate,flag,source_level,merge_method,members_used | PASS |
| B1-Y15-74 rows | 6480 | 6480 | PASS |
| B1-Y15-74 duplicate unit-year | 0 | 0 | PASS |
| B1-Y15-74 grid | 240 units x 1999-2025 | 240 units, missing 0, extra 0 | PASS |
| B2-Y15-74 EU27 only / country matches region list | 0 violations | 0 | PASS |
| B3-Y15-74 source_level values | subset of NUTS2, NUTS2_value_missing, excluded_inconsistent_footing, no_data, old_code_missing | ['NUTS2', 'NUTS2_value_missing', 'no_data', 'old_code_missing'] | PASS |
| B3-Y15-74 rates within 0-100 | all | min 1.2, max 37.0, n=6050 | PASS |
| B3-Y15-74 non-numeric values | 0 | 0 | PASS |
| B3-Y15-74 value present exactly when source_level = NUTS2 | 0 violations | 0 | PASS |
| B3-Y15-74 blank rows have empty merge_method | 0 violations | 0 | PASS |
| B4-Y15-74 direct rows equal source value and flag | 0 diffs | 0 of 5989 direct rows | PASS |
| B5-Y15-74 merged rows (count) | >0 (NL31+NL33, PT16+PT18, PT17 from 2019 ...) | 61 | PASS |
| B5-Y15-74 weighted mean within 0.001 | 0 diffs | 0 (max diff 0.00005) | PASS |
| B5-Y15-74 merged flag = union of member flags | 0 diffs | 0 | PASS |
| B5-Y15-74 members_used in crosswalk sets | 0 violations | 0 | PASS |
| B5-Y15-74 every value row uses an allowed member set | 0 violations | 0 | PASS |
| B5-Y15-74 NL31+NL33 / PT16+PT18 / PT17 use 2016 codes to 2018 and 2024 codes from 2019 | 0 violations | 0 | PASS |
| B6-Y15-74 blank rows: level matches the source (suppressed / old code / no data) | 0 violations | 0 | PASS |
| B6-Y15-74 pre-reform / absent rows are blank (not copied down) | all blank | 0 | PASS |
| B7-Y15-74 EU27 source NUTS-2 codes not mapped | 0 | [] | PASS |
| B8-Y15-74 2021 values flagged b | >= 99% | 1.0000 (n=236) | PASS |
| B8-Y15-74 flag d only FR/ES from 2021 | 0 violations | 0 (d rows 227, countries ['ES', 'FR'], from 2021) | PASS |
| B9-Y15-74 NL/PT 2017 exclusion matches the footing test recomputed here | 0 mismatches | 0 | PASS |
| B9-Y15-74 NL (11 units = 12 regions, 2 merged) and PT (6 units = 7 regions, 2 merged) tested | 17 | 17 (NL 11, PT 6) | PASS |
| B9-Y15-74 excluded rows only in 2017 and only NL/PT | 0 violations | 0 | PASS |
| B1-Y20-64 columns | analysis_unit,country_code,year,unemployment_rate,flag,source_level,merge_method,members_used | analysis_unit,country_code,year,unemployment_rate,flag,source_level,merge_method,members_used | PASS |
| B1-Y20-64 rows | 6480 | 6480 | PASS |
| B1-Y20-64 duplicate unit-year | 0 | 0 | PASS |
| B1-Y20-64 grid | 240 units x 1999-2025 | 240 units, missing 0, extra 0 | PASS |
| B2-Y20-64 EU27 only / country matches region list | 0 violations | 0 | PASS |
| B3-Y20-64 source_level values | subset of NUTS2, NUTS2_value_missing, excluded_inconsistent_footing, no_data, old_code_missing | ['NUTS2', 'NUTS2_value_missing', 'no_data', 'old_code_missing'] | PASS |
| B3-Y20-64 rates within 0-100 | all | min 1.2, max 36.1, n=6036 | PASS |
| B3-Y20-64 non-numeric values | 0 | 0 | PASS |
| B3-Y20-64 value present exactly when source_level = NUTS2 | 0 violations | 0 | PASS |
| B3-Y20-64 blank rows have empty merge_method | 0 violations | 0 | PASS |
| B4-Y20-64 direct rows equal source value and flag | 0 diffs | 0 of 5975 direct rows | PASS |
| B5-Y20-64 merged rows (count) | >0 (NL31+NL33, PT16+PT18, PT17 from 2019 ...) | 61 | PASS |
| B5-Y20-64 weighted mean within 0.001 | 0 diffs | 0 (max diff 0.00005) | PASS |
| B5-Y20-64 merged flag = union of member flags | 0 diffs | 0 | PASS |
| B5-Y20-64 members_used in crosswalk sets | 0 violations | 0 | PASS |
| B5-Y20-64 every value row uses an allowed member set | 0 violations | 0 | PASS |
| B5-Y20-64 NL31+NL33 / PT16+PT18 / PT17 use 2016 codes to 2018 and 2024 codes from 2019 | 0 violations | 0 | PASS |
| B6-Y20-64 blank rows: level matches the source (suppressed / old code / no data) | 0 violations | 0 | PASS |
| B6-Y20-64 pre-reform / absent rows are blank (not copied down) | all blank | 0 | PASS |
| B7-Y20-64 EU27 source NUTS-2 codes not mapped | 0 | [] | PASS |
| B8-Y20-64 2021 values flagged b | >= 99% | 1.0000 (n=235) | PASS |
| B8-Y20-64 flag d only FR/ES from 2021 | 0 violations | 0 (d rows 227, countries ['ES', 'FR'], from 2021) | PASS |
| B9-Y20-64 NL/PT 2017 exclusion matches the footing test recomputed here | 0 mismatches | 0 | PASS |
| B9-Y20-64 NL (11 units = 12 regions, 2 merged) and PT (6 units = 7 regions, 2 merged) tested | 17 | 17 (NL 11, PT 6) | PASS |
| B9-Y20-64 excluded rows only in 2017 and only NL/PT | 0 violations | 0 | PASS |
| C1-earlier download vs new (Y15-74, 2019-2022), codes in both | 0 differences in value or flag | 0 of 1197 | PASS |
| C2-geo-years with a value in the earlier file but absent from the new one | 0 | 0 | PASS |
| C3-geo-years with a value in the new file but absent from the earlier one (excluding EA21) | 0 | 0 | PASS |
| C4-mapped Y15-74 direct rows vs earlier download | 0 differences | 0 of 925 | PASS |

**FINAL: 60 PASS / 0 FAIL**

## Numbers recomputed from the files (informational)

### Coverage Y15-74: units with a value out of 240

| year | units with value |
|---|---|
| 2017 | 239 |
| 2019 | 239 |
| 2020 | 228 |
| 2021 | 236 |
| 2022 | 234 |

### Units missing in 2019, 2020, 2022 (Y15-74)

- 2019 (1): FI20 [NUTS2_value_missing]
- 2020 (12): DE22 [NUTS2_value_missing], DE23 [NUTS2_value_missing], DE24 [NUTS2_value_missing], DE26 [NUTS2_value_missing], DE50 [NUTS2_value_missing], DE73 [NUTS2_value_missing], DEB1 [NUTS2_value_missing], DEB2 [NUTS2_value_missing], DEC0 [NUTS2_value_missing], DED4 [NUTS2_value_missing], FI20 [NUTS2_value_missing], PL43 [NUTS2_value_missing]
- 2022 (6): DE22 [NUTS2_value_missing], DE23 [NUTS2_value_missing], DEB2 [NUTS2_value_missing], FI20 [NUTS2_value_missing], FRY5 [no_data], PL43 [NUTS2_value_missing]

### Flag counts per year (Y15-74, rows with a value)

| year | (none) | b | bd | bdu | bu | d | du | u |
|---|---|---|---|---|---|---|---|---|
| 2017 | 219 | 19 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2018 | 198 | 37 | 0 | 0 | 0 | 0 | 0 | 4 |
| 2019 | 214 | 21 | 0 | 0 | 2 | 0 | 0 | 2 |
| 2020 | 195 | 17 | 0 | 0 | 11 | 0 | 0 | 5 |
| 2021 | 0 | 175 | 44 | 1 | 16 | 0 | 0 | 0 |
| 2022 | 169 | 0 | 0 | 0 | 0 | 44 | 1 | 20 |

### Footing status NL/PT (Y15-74), recomputed

| unit | status |
|---|---|
| NL11 | consistent |
| NL12 | consistent |
| NL13 | consistent |
| NL21 | consistent |
| NL22 | consistent |
| NL23 | consistent |
| NL31+NL33 | consistent |
| NL32 | consistent |
| NL34 | consistent |
| NL41 | consistent |
| NL42 | consistent |
| PT11 | consistent |
| PT15 | consistent |
| PT16+PT18 | consistent |
| PT17 | consistent |
| PT20 | consistent |
| PT30 | consistent |

### Coverage Y20-64: units with a value out of 240

| year | units with value |
|---|---|
| 2017 | 239 |
| 2019 | 238 |
| 2020 | 225 |
| 2021 | 235 |
| 2022 | 233 |

### Units missing in 2019, 2020, 2022 (Y20-64)

- 2019 (2): DEB2 [NUTS2_value_missing], FI20 [NUTS2_value_missing]
- 2020 (15): DE22 [NUTS2_value_missing], DE23 [NUTS2_value_missing], DE24 [NUTS2_value_missing], DE26 [NUTS2_value_missing], DE27 [NUTS2_value_missing], DE50 [NUTS2_value_missing], DE72 [NUTS2_value_missing], DE73 [NUTS2_value_missing], DEB1 [NUTS2_value_missing], DEB2 [NUTS2_value_missing], DEC0 [NUTS2_value_missing], DED4 [NUTS2_value_missing], DED5 [NUTS2_value_missing], FI20 [NUTS2_value_missing], PL43 [NUTS2_value_missing]
- 2022 (7): DE22 [NUTS2_value_missing], DE23 [NUTS2_value_missing], DE73 [NUTS2_value_missing], DEB2 [NUTS2_value_missing], FI20 [NUTS2_value_missing], FRY5 [no_data], PL43 [NUTS2_value_missing]

### Flag counts per year (Y20-64, rows with a value)

| year | (none) | b | bd | bdu | bu | d | du | u |
|---|---|---|---|---|---|---|---|---|
| 2017 | 219 | 19 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2018 | 198 | 37 | 0 | 0 | 0 | 0 | 0 | 4 |
| 2019 | 212 | 21 | 0 | 0 | 2 | 0 | 0 | 3 |
| 2020 | 194 | 15 | 0 | 0 | 10 | 0 | 0 | 6 |
| 2021 | 0 | 174 | 44 | 1 | 16 | 0 | 0 | 0 |
| 2022 | 163 | 0 | 0 | 0 | 0 | 44 | 1 | 25 |

### Footing status NL/PT (Y20-64), recomputed

| unit | status |
|---|---|
| NL11 | consistent |
| NL12 | consistent |
| NL13 | consistent |
| NL21 | consistent |
| NL22 | consistent |
| NL23 | consistent |
| NL31+NL33 | consistent |
| NL32 | consistent |
| NL34 | consistent |
| NL41 | consistent |
| NL42 | consistent |
| PT11 | consistent |
| PT15 | consistent |
| PT16+PT18 | consistent |
| PT17 | consistent |
| PT20 | consistent |
| PT30 | consistent |

## Interpretation notes

- The footing test is recomputed independently: (1) population of the 2016-code set equals that of the 2024-code set in 2017-2019 (<= 0.5), (2) no `b` flag on the 2018 or 2019 value, (3) aggregation type is informational.
- Weighted means compared at 0.001; direct copies exactly; population weights from demo_r_pjangroup (sex T, age TOTAL).
- The earlier download is used only for comparison (C1-C4), never as a source.
