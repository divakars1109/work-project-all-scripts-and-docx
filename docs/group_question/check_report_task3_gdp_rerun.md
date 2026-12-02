# Task 3, Section B (GDP) re-run

Run from `D:\D Drive\Nova Final Thesis-Project\project csv's and dataset\claudecode`. Data read-only from `D:\D Drive\Nova Final Thesis-Project\project csv's and dataset\Data_for_new_question`. Missing = empty string only.

| ID | expected | found | result |
|---|---|---|---|
| B1-rows | 6000 | 6000 | PASS |
| B1-duplicates | 0 | 0 | PASS |
| B1-240 units x 2000-2024 | no missing/extra | 240 units, missing 0, extra 0 | PASS |
| B1-units = region list | identical | only-file [], only-list [] | PASS |
| B2-direct rows | 5798 | 5798 | PASS |
| B2-members_used valid | 0 invalid | 0 | PASS |
| B2-value diffs | 0 | 0 | PASS |
| B3-sum rows | 75 | 75 | PASS |
| B3-members = 2024-coded set | 0 mismatches | 0 | PASS |
| B3-gdp_mio_pps = sum of MIO_PPS | 0 diffs | 0 (max diff 2.91e-11) | PASS |
| B3-per-HAB within 0.1 | 0 diffs | 0 (max diff 0.0499) | PASS |
| B4-level-only rows | 94 (FRY5 2000-2013 = 14, 8 RO units 2002-2011 = 80) | 94 ({'FRY5': 14, 'RO11': 10, 'RO12': 10, 'RO21': 10, 'RO22': 10, 'RO31': 10, 'RO32': 10, 'RO41': 10, 'RO42': 10}) | PASS |
| B4-per-HAB blank | all 94 blank | 94 blank | PASS |
| B4-gdp_mio_pps = MIO_PPS source | 0 diffs | 0 | PASS |
| B4-source has no PPS_EU27_2020_HAB | 0 geo-years with a value | 0 | PASS |
| B5-empty merge_method rows | 33 (BE 2000-2002, 11 units) | 33 (['BE'], 11 units, years [2000, 2001, 2002]) | PASS |
| B5-source has MIO_PPS for a complete member set | 0 | 0 | PASS |
| B5-source has MIO_PPS for any single member | 0 | 0 | PASS |
| B6-per-HAB blank count | 127 | 127 | PASS |
| B6-MIO blank count | 33 | 33 | PASS |
| B6-per-HAB blanks recoverable | 0 | 0 | PASS |
| B6-MIO blanks recoverable | 0 | 0 | PASS |
| B7-N per year | 25 values as in brief | all match | PASS |
| B7-complete 2010-2019 | 231 | 231 | PASS |
| B8-evaluated country-years | 672 | 672 | PASS |
| B8-sum + ZZ within 0.05% | 672 of 672 | 672 of 672 | PASS |
| B8-skipped | 3 (BE 2000-2002) | 3 [('BE', 2000), ('BE', 2001), ('BE', 2002)] | PASS |
| B9-|d ln per-HAB| > 0.25 | BG34 2022, ES53 2020, IE05 2015 | [('BG34', 2022), ('ES53', 2020), ('IE05', 2015)] | PASS |

**FINAL: 28 PASS / 0 FAIL**

## Notes

- Recoverable = some allowed member set (own members from the region list, or either alternative set for the three pair units) has a source value for every member in that year. For per-HAB blanks on a multi-member set both HAB and MIO_PPS of each member are required.
- B9 years refer to the later year of the year-on-year change.
- Tolerances: direct copies 1e-9; B3 MIO sum 1e-6, per-HAB 0.1; B8 0.05% relative.
