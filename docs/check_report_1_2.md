# Independent verification report (Tasks 1-2)

Script: `verify_tasks_1_2.py`. Data folder read-only. **31 PASS / 0 FAIL** out of 31 checks.

Note: the 'originals' files are named `*.sdmx.csv` (not `*.sdmx`); they are SDMX-CSV exports and were used for A1/A2.

| ID | expected | found | PASS/FAIL |
|---|---|---|---|
| A1.rows | 66,400 rows each side | sdmx=66,400, csv=66,400, dup keys sdmx/csv=0/0 | PASS |
| A1.diffs | 0 differences | 0 (only-in-one-side=0, value=0, flag=0, conf_status=0) | PASS |
| A2.rows | 9,000 rows each side | sdmx=9,000, csv=9,000, dup keys sdmx/csv=0/0 | PASS |
| A2.diffs | 0 differences | 0 (only-in-one-side=0, value=0, flag=0, conf_status=0) | PASS |
| A3.rows | 91,986 rows each side | filtered raw=91,986, extract=91,986, dup keys=0/0 | PASS |
| A3.diffs | 0 differences | 0 (only-in-one-side=0, value=0) | PASS |
| B1 | 242 rows, unique, no ZZ, 27 countries, counts = workbook | rows=242, unique=True, ZZ=0, countries=27, workbook L2 non-ZZ=242, country-count mismatches=0 | PASS |
| B2 | 240 units; only NL31+NL33 and PT16+PT18 have 2 members | units=240, units with >1 member={'NL31+NL33': ['NL31', 'NL33'], 'PT16+PT18': ['PT16', 'PT18']} | PASS |
| B3.rows | 240 rows = 2016-side EU27 L2 non-ZZ codes | rows=240, unique code_2016=240, workbook 2016-side=240, symmetric diff=0 | PASS |
| B3.relation | only HR04, ES52, ES63, ES64 non-identical | non-identical=['ES52', 'ES63', 'ES64', 'HR04'] (values: ['renamed, same code', 'split, not separable']) | PASS |
| B4 | 244 rows = EU27 L2 non-ZZ in sheet NUTS2024 | rows=244, unique code_2024=244, workbook=244, symmetric diff=0 | PASS |
| B5.absent | NL31, NL33, PT16, PT17, PT18 | absent (no row)=['NL31', 'NL33', 'PT16', 'PT17', 'PT18']; absent (no non-missing value)=['NL31', 'NL33', 'PT16', 'PT17', 'PT18'] | PASS |
| B5.extra | NL35, NL36, PT19, PT1A, PT1B, PT1C, PT1D | extra 4-char EU27 non-ZZ codes in gdp not in list=['NL35', 'NL36', 'PT19', 'PT1A', 'PT1B', 'PT1C', 'PT1D'] | PASS |
| B6.counts | 13/13, 1/2, 7/7 | PT16+PT18 (2021)=13, PT19+PT1C+PT1D (2024)=13, PT17 (2021)=1, PT1A+PT1B (2024)=2, NL31+NL33 (2021)=7, NL35+NL36 (2024)=7 | PASS |
| B6.changes | every differing NUTS3 code listed in 'Changes NUTS-3' | 2021-only=49, 2024-only=48; not in sheet (Code 2021 col)=0; (Code 2024 col)=0 | PASS |
| B7 | 27 countries within 0.05% (2019, MIO_PPS_EU27_2020) | 27/27 within tolerance; max rel diff=0.0005% | PASS |
| C1.N | {2010: 128, 2014: 154, 2019: 167, 2020: 141, 2023: 186} | {2010: 128, 2014: 154, 2019: 167, 2020: 141, 2023: 186} | PASS |
| C1.every | 119 units in every year 2010-2019 | 119 | PASS |
| C2.N | {2010: 128, 2014: 154, 2019: 167} | {2010: 128, 2014: 154, 2019: 167} | PASS |
| C2.every | 111 units in every year 2010-2019 | 111 | PASS |
| C3.N | {2010: 208, 2014: 217, 2019: 219, 2020: 209, 2024: 222} | {2010: 208, 2014: 217, 2019: 219, 2020: 209, 2024: 222} | PASS |
| C3.every | 196 units in every year 2010-2019 | 196 | PASS |
| D1 | 9,600 rows = 240 units x 20 years (2006-2025) x 2 indicators, no dup keys | rows=9,600, units=240, years=2006-2025 (20), indicators=['I_IUSE', 'I_IUSNET'], dup keys=0, distinct keys=9600 | PASS |
| D2 | 5,028 direct rows, value = raw value of members_used | 5,028 rows, mismatches=0 | PASS |
| D3 | 71 pop-weighted rows, recomputed within 0.0001 | 71 rows, mismatches=0, max abs diff=0.000046 | PASS |
| D4.mismatch | 0 mismatches over non-NUTS2 rows | 0 of 4,501 | PASS |
| D4.counts | {'NUTS2': 5099, 'NUTS1_only_missing': 2535, 'no_data': 1525, 'country_only_missing': 263, 'old_code_missing': 178} | {'NUTS2': 5099, 'NUTS1_only_missing': 2535, 'no_data': 1525, 'country_only_missing': 263, 'old_code_missing': 178} | PASS |
| D4.nonNUTS2_has_value | 0 non-NUTS2 rows with a value; 0 NUTS2 rows without | 0 / 0 | PASS |
| E1 | max \|HTC-(C_HTC+KIS_HTC)\| <= 0.3 | max gap=0.100 over 2,782 geo-years; >0.3: 0 | PASS |
| E2.other | no exceptions other than FR 2012, PL 2008-2012 | 486 evaluable country-years; exceptions=[('FR', 2012), ('PL', 2008), ('PL', 2009), ('PL', 2010), ('PL', 2011), ('PL', 2012)]; others=0; not evaluable=0 | PASS |
| E2.expected | FR 2012 and PL 2008-2012 are exceptions | expected exceptions not found=0 | PASS |
