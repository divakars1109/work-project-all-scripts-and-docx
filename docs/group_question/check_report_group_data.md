> **Note:** the group question does not use the parts of this report about unemployment, high-tech employment (HTEC) or the internet-use and broadband (`isoc`) files.

# Group-data independent verification

Data read-only from `Data_for_new_question` and `moughit's work`. Source values read from the untouched SDMX originals / raw files; keys from `data/keys`. Missing = empty string only. Raw files are referred to by their current names (see check 10b).

File-tree digest (SHA-256 over 46 files, data + X folder + scripts + docs excluding this script and report): `514ff77814a3b6b5a9d1b4003191a9ae2d7e102b8ceb1a81bd44b350f81e2cb4`

| ID | expected | found | result |
|---|---|---|---|
| K1-region list: units / rows | 240 analysis_units from 242 region rows | 240 units from 242 rows | PASS |
| K1-region list: analysis_unit blank / duplicate codes | 0 / 0 | 0 / 0 | PASS |
| K2-countries in region list EU27 only | 27 countries, no UK | 27 [] | PASS |
| K3-each unit has one country | 0 violations | 0 | PASS |
| K4-crosswalk rows without analysis_unit are only the HR04 'split, not separable' row | 1 row (HR04 -> HR02+HR05+HR06) | 1 row(s): HR04 -> HR06, HR05, HR02; 2024 crosswalk blanks 0 | PASS |
| K4-crosswalk analysis_unit values all in region list | 0 not in list | none | PASS |
| K5-every unit appears in the 2024 crosswalk; in the 2016 crosswalk except the 3 HR units covered by the HR04 split row | 240 in 2024; 2016 missing = HR02, HR05, HR06 | 240 in 2024; 2016 missing: HR02, HR05, HR06 | PASS |
| K6-key files decode as UTF-8 (labels only; codes are ASCII) | all decode | all decode | PASS |
| X0-X file identical to copy in data_processed | same SHA-256 | d6bc0470b828 vs d6bc0470b828 | PASS |
| S1-employment raw csv rows / cell diffs vs SDMX original | 436176 rows / 0 diffs | 436176 rows / 0 diffs | PASS |
| S1-unemployment raw csv rows / cell diffs vs SDMX original | 121160 rows / 0 diffs | 121160 rows / 0 diffs | PASS |
| S2-source dimensions | employment: unit PC, sex T; unemployment: unit PC, sex T, isced11 TOTAL, freq A | emp unit ['PC']; un unit ['PC'], isced11 ['TOTAL'], freq ['A'] | PASS |
| S3-source duplicates (emp Y15-64; unemp Y15-74, Y20-64) | 0 / 0 | 0 / 0 | PASS |
| S4-population source dimensions | unit NR, sex T, age TOTAL | ['NR'], ['T'], ['TOTAL'] | PASS |
| S5-GDP source units present | PPS_EU27_2020_HAB and MIO_PPS_EU27_2020 | ['MIO_PPS_EU27_2020', 'PPS_EU27_2020_HAB'] | PASS |
| 1a-employment units = region list | 0 extra, 0 missing | 0 extra, 0 missing (240 units) | PASS |
| 1b-employment country_code = region list (EU27 only) | 0 violations | 0 | PASS |
| 1c-employment grid 1999-2025 | 6480 unit-years, missing 0, extra 0 | 6480 rows, missing 0, extra 0 | PASS |
| 1d-employment duplicate unit-year | 0 | 0 | PASS |
| 1a-unemp15-74 units = region list | 0 extra, 0 missing | 0 extra, 0 missing (240 units) | PASS |
| 1b-unemp15-74 country_code = region list (EU27 only) | 0 violations | 0 | PASS |
| 1c-unemp15-74 grid 1999-2025 | 6480 unit-years, missing 0, extra 0 | 6480 rows, missing 0, extra 0 | PASS |
| 1d-unemp15-74 duplicate unit-year | 0 | 0 | PASS |
| 1a-unemp20-64 units = region list | 0 extra, 0 missing | 0 extra, 0 missing (240 units) | PASS |
| 1b-unemp20-64 country_code = region list (EU27 only) | 0 violations | 0 | PASS |
| 1c-unemp20-64 grid 1999-2025 | 6480 unit-years, missing 0, extra 0 | 6480 rows, missing 0, extra 0 | PASS |
| 1d-unemp20-64 duplicate unit-year | 0 | 0 | PASS |
| 1a-population units = region list | 0 extra, 0 missing | 0 extra, 0 missing (240 units) | PASS |
| 1b-population country_code = region list (EU27 only) | 0 violations | 0 | PASS |
| 1c-population grid 2000-2025 | 6240 unit-years, missing 0, extra 0 | 6240 rows, missing 0, extra 0 | PASS |
| 1d-population duplicate unit-year | 0 | 0 | PASS |
| 1a-GDP units = region list | 0 extra, 0 missing | 0 extra, 0 missing (240 units) | PASS |
| 1b-GDP country_code = region list (EU27 only) | 0 violations | 0 | PASS |
| 1c-GDP grid 2000-2024 | 6000 unit-years, missing 0, extra 0 | 6000 rows, missing 0, extra 0 | PASS |
| 1d-GDP duplicate unit-year | 0 | 0 | PASS |
| 1a-X units = region list | 0 extra, 0 missing | 0 extra, 0 missing (240 units, 240 rows) | PASS |
| 1b-X country_code = region list | 0 violations | 0 | PASS |
| 1d-X duplicate analysis_unit | 0 | 0 | PASS |
| 1e-X columns | analysis_unit,country_code,github_contributors,github_per_100k,so_active_2019,so_per_100k,population_2019,gdp_pps_per_inhabitant_2019,income_group,excess_github,excess_so,missing_reason | analysis_unit,country_code,github_contributors,github_per_100k,so_active_2019,so_per_100k,population_2019,gdp_pps_per_inhabitant_2019,income_group,excess_github,excess_so,missing_reason | PASS |
| 3a-employment source_level values known | subset of NUTS2, NUTS2_value_missing, excluded_inconsistent_footing, no_data, old_code_missing | ['NUTS2', 'no_data', 'old_code_missing'] | PASS |
| 3a-employment rows deliberately excluded (source has a value but file is blank) | 0 | 0 | PASS |
| 3b-employment values within 0-100 | all | min 30.3, max 84.6, n=6140 | PASS |
| 3b-employment non-numeric values | 0 | 0 | PASS |
| 3b-employment value present exactly when source_level = NUTS2 | 0 violations | 0 | PASS |
| 3b-employment blank rows have empty merge_method | 0 violations | 0 | PASS |
| 3c-employment direct rows equal source value and flag | 0 diffs | 0 of 6079 direct rows | PASS |
| 2a-employment merged rows (count) | >0 | 61 | PASS |
| 3d-employment weighted mean recomputed within 0.001 | 0 diffs | 0 (max diff 0.00005, 61 merged rows) | PASS |
| 5a-employment merged flag = union of member source flags | 0 diffs | 0 | PASS |
| 2b-employment merged members_used in crosswalk sets | 0 violations | 0 | PASS |
| 2b-employment every value row uses an allowed member set | 0 violations | 0 | PASS |
| 2c-employment every member code exists in region list / crosswalks | 0 unknown codes | none | PASS |
| 2a-employment NL31+NL33 / PT16+PT18 / PT17: 2016 codes to 2018, 2024 codes from 2019 | 0 violations | 0 | PASS |
| 3e-employment blank rows: source has a complete value for some allowed member set | 0 (nothing recoverable / filled-out) | 0 | PASS |
| 3e-employment blank rows: label (suppressed / old code / no data) matches the source | 0 violations | 0 | PASS |
| 3e-employment old_code_missing / no_data rows are blank (no copy-down) | all blank | 0 | PASS |
| 2d-employment EU27 source NUTS-2 codes not mapped | 0 | none | PASS |
| 3a-unemp15-74 source_level values known | subset of NUTS2, NUTS2_value_missing, excluded_inconsistent_footing, no_data, old_code_missing | ['NUTS2', 'NUTS2_value_missing', 'no_data', 'old_code_missing'] | PASS |
| 3a-unemp15-74 rows deliberately excluded (source has a value but file is blank) | 0 | 0 | PASS |
| 3b-unemp15-74 values within 0-100 | all | min 1.2, max 37.0, n=6050 | PASS |
| 3b-unemp15-74 non-numeric values | 0 | 0 | PASS |
| 3b-unemp15-74 value present exactly when source_level = NUTS2 | 0 violations | 0 | PASS |
| 3b-unemp15-74 blank rows have empty merge_method | 0 violations | 0 | PASS |
| 3c-unemp15-74 direct rows equal source value and flag | 0 diffs | 0 of 5989 direct rows | PASS |
| 2a-unemp15-74 merged rows (count) | >0 | 61 | PASS |
| 3d-unemp15-74 weighted mean recomputed within 0.001 | 0 diffs | 0 (max diff 0.00005, 61 merged rows) | PASS |
| 5a-unemp15-74 merged flag = union of member source flags | 0 diffs | 0 | PASS |
| 2b-unemp15-74 merged members_used in crosswalk sets | 0 violations | 0 | PASS |
| 2b-unemp15-74 every value row uses an allowed member set | 0 violations | 0 | PASS |
| 2c-unemp15-74 every member code exists in region list / crosswalks | 0 unknown codes | none | PASS |
| 2a-unemp15-74 NL31+NL33 / PT16+PT18 / PT17: 2016 codes to 2018, 2024 codes from 2019 | 0 violations | 0 | PASS |
| 3e-unemp15-74 blank rows: source has a complete value for some allowed member set | 0 (nothing recoverable / filled-out) | 0 | PASS |
| 3e-unemp15-74 blank rows: label (suppressed / old code / no data) matches the source | 0 violations | 0 | PASS |
| 3e-unemp15-74 old_code_missing / no_data rows are blank (no copy-down) | all blank | 0 | PASS |
| 2d-unemp15-74 EU27 source NUTS-2 codes not mapped | 0 | none | PASS |
| 3a-unemp20-64 source_level values known | subset of NUTS2, NUTS2_value_missing, excluded_inconsistent_footing, no_data, old_code_missing | ['NUTS2', 'NUTS2_value_missing', 'no_data', 'old_code_missing'] | PASS |
| 3a-unemp20-64 rows deliberately excluded (source has a value but file is blank) | 0 | 0 | PASS |
| 3b-unemp20-64 values within 0-100 | all | min 1.2, max 36.1, n=6036 | PASS |
| 3b-unemp20-64 non-numeric values | 0 | 0 | PASS |
| 3b-unemp20-64 value present exactly when source_level = NUTS2 | 0 violations | 0 | PASS |
| 3b-unemp20-64 blank rows have empty merge_method | 0 violations | 0 | PASS |
| 3c-unemp20-64 direct rows equal source value and flag | 0 diffs | 0 of 5975 direct rows | PASS |
| 2a-unemp20-64 merged rows (count) | >0 | 61 | PASS |
| 3d-unemp20-64 weighted mean recomputed within 0.001 | 0 diffs | 0 (max diff 0.00005, 61 merged rows) | PASS |
| 5a-unemp20-64 merged flag = union of member source flags | 0 diffs | 0 | PASS |
| 2b-unemp20-64 merged members_used in crosswalk sets | 0 violations | 0 | PASS |
| 2b-unemp20-64 every value row uses an allowed member set | 0 violations | 0 | PASS |
| 2c-unemp20-64 every member code exists in region list / crosswalks | 0 unknown codes | none | PASS |
| 2a-unemp20-64 NL31+NL33 / PT16+PT18 / PT17: 2016 codes to 2018, 2024 codes from 2019 | 0 violations | 0 | PASS |
| 3e-unemp20-64 blank rows: source has a complete value for some allowed member set | 0 (nothing recoverable / filled-out) | 0 | PASS |
| 3e-unemp20-64 blank rows: label (suppressed / old code / no data) matches the source | 0 violations | 0 | PASS |
| 3e-unemp20-64 old_code_missing / no_data rows are blank (no copy-down) | all blank | 0 | PASS |
| 2d-unemp20-64 EU27 source NUTS-2 codes not mapped | 0 | none | PASS |
| 3c-population direct rows equal source | 0 diffs | 0 of 5903 | PASS |
| 3d-population sum-of-members rows recomputed | 0 diffs | 0 of 54 | PASS |
| 2b-population every value row uses an allowed member set (except old-code fills) | 0 violations | 0 | PASS |
| 3c-population old-code fill rows equal the old-code source value | 0 diffs | 0 of 9 | PASS |
| 2c-population every member code exists in keys (old-code fills excepted) | 0 unknown | none | PASS |
| 3e-population blank rows: source has a population for some allowed member set | 0 (nothing recoverable) | 0 | PASS |
| 3b-population values positive and plausible | 0 < pop < 15,000,000 | min 25706, max 12549288 | PASS |
| 3b-population blank-row merge_method empty | 0 violations | 0 | PASS |
| 2e-region list text `pop_gap_fix` ('Not yet applied') agrees with the population file | no unit listed as not applied that is filled in the file | 9 listed, 9 are filled in the population file | FAIL |
| 2f-merged units: old and new member sets have the same population (same territory), 2017-2022 | 0 diffs > 0.5 | 0 of 18 comparisons (max 0.0) | PASS |
| 3c-GDP direct rows equal source (per head and MIO_PPS) | 0 diffs | 0 of 5798 | PASS |
| 2b-GDP merged rows use allowed member sets | 0 violations | 0 | PASS |
| 3d-GDP merged rows recomputed (MIO sum exact; per head within 0.1) | 0 diffs | 0 of 75 (max MIO diff 2.91e-11, per-head 0.0499) | PASS |
| 3c-GDP 'level only' rows: MIO_PPS equals source and per-head truly absent in source | 0 diffs | 0 of 94 | PASS |
| 3e-GDP blank rows: source has no per-head or MIO_PPS value for any allowed member set | 0 (nothing recoverable) | 0 of 33 blank rows | PASS |
| 3b-GDP per-head values positive and plausible | 0 < v < 200,000 | min 3400, max 107200 | PASS |
| 2c-GDP every member code exists in keys | 0 unknown | none | PASS |
| 2d-GDP EU27 source NUTS-2 codes not mapped | 0 | none | PASS |
| 2d-population EU27 source NUTS-2 codes not mapped | 0 | none | PASS |
| 2g-merged units: population and GDP files use only the two allowed member sets | subset of {2016 set, 2024 set} | ok | PASS |
| 4a-X population_2019 = population file 2019 | 0 differences | 0 differences (max 0.0); missing in X 0 | PASS |
| 4b-X gdp_pps_per_inhabitant_2019 = GDP file 2019 (rounding only, < 1) | all differences < 1 | 3 units differ, max 0.90; >= 1: 0 | PASS |
| 4c-X GDP 2019 values are integers (X was rounded) | all integer | 0 | PASS |
| 4d-github_per_100k recomputed (<= 1e-3) | 0 above 1e-3 | max 0.000050; blank iff count blank: True | PASS |
| 4d-so_per_100k recomputed (<= 1e-3) | 0 above 1e-3 | max 0.000050; blank iff count blank: True | PASS |
| 4e-excess_github recomputed (OLS ln(count) on ln(pop), ln(GDP); residual / sd, ddof 1) | max abs diff <= 5e-4 | max 0.000095 on 232 units (ddof 0 would give max 0.007293) | PASS |
| 4e-excess_github present exactly for units with count > 0 and covariates | same set | model sample 232, file non-blank 232 | PASS |
| 4e-excess_github mean of standardised residual (in file) is 0 | /mean/ <= 5e-3 | 0.00000, sd 1.0000 | PASS |
| 4f-doc: excess_github range as documented | GitHub -3.4..2.5; SO -2.2..2.6 | -3.4..2.5 | PASS |
| 4e-excess_so recomputed (OLS ln(count) on ln(pop), ln(GDP); residual / sd, ddof 1) | max abs diff <= 5e-4 | max 0.000124 on 234 units (ddof 0 would give max 0.005457) | PASS |
| 4e-excess_so present exactly for units with count > 0 and covariates | same set | model sample 234, file non-blank 234 | PASS |
| 4e-excess_so mean of standardised residual (in file) is 0 | /mean/ <= 5e-3 | -0.00000, sd 1.0000 | PASS |
| 4f-doc: excess_so range as documented | GitHub -3.4..2.5; SO -2.2..2.6 | -2.2..2.6 | PASS |
| 4f-doc: R-squared as documented | GitHub 0.72, Stack Overflow 0.76 | {'GitHub': 0.718, 'Stack Overflow': 0.758} | PASS |
| 4f-doc: GitHub total / units / min / max | 89,015 / 232 / 1 / 6,454 | 89,015 / 232 / 1 / 6,454 | PASS |
| 4f-doc: Stack Overflow total / min / max | 63,961 / 0 / 4,228 | 63,961 / 0 / 4,228 | PASS |
| 4f-doc: github_per_100k range 0.36-176 and top 3 (Berlin, Prague, Stockholm) | 0.36..176 (documented value rounds 0.355 up); DE30, CZ01, SE11 | 0.355..176.1; ['DE30', 'CZ01', 'SE11'] | PASS |
| 4f-doc: so_per_100k range 0-108.5 | 0..108.5 | 0.0..108.5 | PASS |
| 4f-doc: every column of the X file is described in Columns.docx | 0 undocumented | none | PASS |
| 4g-income_group = terciles of GDP 2019 (cut points recomputed) | 0 mismatches | 0 mismatches; cuts 24000.0 / 33100.0; counts {'middle': 81, 'high': 79, 'low': 80} | PASS |
| 4g-doc: income group sizes and cuts | low 80 (<= 24,000), middle 81 (<= 33,100), high 79 | low 80 (max 23800), middle 81 (max 33100), high 79 | PASS |
| 8a-no count blank for Stack Overflow; zero SO users list | SO count never blank | blank 0; zero 6: FI20, FRY1, FRY2, FRY3, FRY4, FRY5 | PASS |
| 8a-GitHub blanks are genuine blanks (not zero-filled): github_per_100k also blank, no GitHub zeros | blank 8, zeros 0 | blank 8: ES63, ES64, FRY1, FRY5, HR02, HR05, HR06, PT20; zeros 0 | PASS |
| 8b-blank excess_so = units with zero SO users (not filled) | same set | 6 blank; zero users 6 | PASS |
| 8b-blank excess_github = units with blank GitHub (not filled) | same set | 8 blank; blank GitHub 8 | PASS |
| 8c-missing_reason agrees with the blanks | 0 mismatches | 0 | PASS |
| 8c-missing_reason blank only for complete rows | 0 violations | 0 | PASS |
| 8d-so_per_100k for zero-user units is 0.0 (a computed zero, not a fill) | 0.0 for all zero-user units | 0.0 | PASS |
| 5b-employment 15-64 flag of every value row = union of member source flags (flags preserved) | 0 diffs; letters subset of b,d,u | 0 diffs of 6140; letters ['b', 'd', 'u'] | PASS |
| 5b-unemployment 15-74 flag of every value row = union of member source flags (flags preserved) | 0 diffs; letters subset of b,d,u | 0 diffs of 6050; letters ['b', 'd', 'u'] | PASS |
| 5b-unemployment 20-64 flag of every value row = union of member source flags (flags preserved) | 0 diffs; letters subset of b,d,u | 0 diffs of 6036; letters ['b', 'd', 'u'] | PASS |
| 6a-join X with employment and both unemployment files on analysis_unit (one_to_one validated, year-2019 slice; not saved) | 240 rows, no one-to-many | 240 | PASS |
| 6a-outcome files: exactly one row per unit-year (so a unit-level join to X cannot multiply rows) | 0 duplicates | 0 | PASS |
| 6b-sample counts consistent (both <= SO, GitHub; all-3 + X <= all-3) | true | true | PASS |
| 10a-scripts reference only file names that exist | 0 missing | 7 missing names in 3 scripts | FAIL |
| 10b-names given in the brief exist / are used by any script | 3 of 3 exist | 0 of 3 exist; scripts using these names: none | FAIL |
| 10c-scripts with a hard-coded `claudecode` location guard that fails from scripts/ | 0 | 5: download_eurostat.py, extract_htec.py, profile_htec.py, verify_task3.py, verify_task3_gdp.py | FAIL |
| H1-no input file changed during the run (SHA-256 before vs after, all files under data, moughit's work, scripts, docs) | 0 changed | 0 changed of 46 files | PASS |

**FINAL: 147 PASS / 4 FAIL**

## Failures

### 2e-region list text `pop_gap_fix` ('Not yet applied') agrees with the population file

Expected no unit listed as not applied that is filled in the file; found 9 listed, 9 are filled in the population file. 

### 10a-scripts reference only file names that exist

Expected 0 missing; found 7 missing names in 3 scripts. 

### 10b-names given in the brief exist / are used by any script

Expected 3 of 3 exist; found 0 of 3 exist; scripts using these names: none. 

### 10c-scripts with a hard-coded `claudecode` location guard that fails from scripts/

Expected 0; found 5: download_eurostat.py, extract_htec.py, profile_htec.py, verify_task3.py, verify_task3_gdp.py. 

## Problems needing your decision

1. Region list `pop_gap_fix` still says 'Not yet applied' for 9 Greek units (EL51, EL52, EL53, EL54, EL61, EL62, EL63, EL64, EL65), but the population file already has these 2011 values filled from the old code (9 of 9 found as `filled_from_old_code`). The fill is a copy of the old-code value for 2011 only; it does not touch 2019. Decision: keep or blank the fill; update the stale text in the key.
2. X: 6 units have **zero Stack Overflow users** (FI20, FRY1, FRY2, FRY3, FRY4, FRY5); `excess_so` is blank (not filled), `so_per_100k` is 0.0. Decision: drop from the Stack Overflow sample (default here) or model separately. All five French overseas units and FI20 (Aland, 8 GitHub contributors) are affected.
3. X: 8 units have **no GitHub value** (ES63, ES64, FRY1, FRY5, HR02, HR05, HR06, PT20); `excess_github` blank. HR02/HR05/HR06 are blank because Wachs et al. place GitHub users at the 2016 code HR04 (one unit that was split in 2021), not because users are absent. Decision: drop, or merge HR02+HR05+HR06 as one unit for the GitHub sample.
4. Reproducibility: 7 file names in scripts do not exist (scripts: download_unemployment.py, verify_task4.py, verify_tasks_1_2.py). `verify_tasks_1_2.py` needs `isoc_r_iuse_i.csv` and `isoc_r_broad_h.csv` (should be in data_raw), their originals (should be in data_raw/originals, now named `<table>_sdmx.csv`, not `<table>.sdmx.csv`) and `isoc_r_iuse_i_mapped_to_240_units.csv` (data_processed); none is in the project (Task 1-2 digitisation data, not used by the group part). `download_unemployment.py` and `verify_task4.py` need `claudecode/data_clean/unemployment_nuts2_2019_2022.csv`. No script was edited.
5. Reproducibility: 5 scripts (download_eurostat.py, extract_htec.py, profile_htec.py, verify_task3.py, verify_task3_gdp.py) stop at the start unless run from a folder named `claudecode` (location guard); the scripts now live in `Data_for_new_question/scripts`. `download_eurostat.py` also writes next to itself (`raw_original`, which does not exist) and `download_unemployment.py` loads it as a template. They run only after copying to `.../project csv's and dataset/claudecode`, as in the original workflow.
6. The folder `claudecode` is empty. `verify_task4.py` and `download_unemployment.py` read `claudecode/data_clean/unemployment_nuts2_2019_2022.csv` (comparison with an earlier download, checks C1-C4 in the Task 4 report), so those checks cannot be re-run until the file is restored or the checks are dropped.
7. The three raw names in the brief (`lfst_r_lfe2emprt_employment.csv`, `nama_10r_GDP.csv`, `htec_emp_reg2_hightech_jobs.csv`) do not exist anywhere in the project, and no script uses them. Current names are `lfst_r_lfe2emprt.csv`, `nama_10r_2gdp.csv`, `htec_emp_reg2.csv` (in `data_raw`); the scripts already use these. This validation used the current names. If the files were meant to be renamed to the brief's names, that has not happened.

## Numbers recomputed from the files (informational)

### SAMPLE SIZES (units out of 240)

- Units with X: Stack Overflow (`excess_so`) 234, GitHub (`excess_github`) 232, both 228.
- 'all 3' = value in 2019, 2020 and 2022; 'placebo' = value in 2017 and 2019 (2017-2019 change); no X condition in the first column of each block.

| outcome | all 3 (no X) | all 3 + SO | all 3 + GitHub | all 3 + both | placebo (no X) | placebo + SO | placebo + GitHub | placebo + both | 2017+2019+2020+2022 + both |
|---|---|---|---|---|---|---|---|---|---|
| employment 15-64 | 239 | 234 | 232 | 228 | 240 | 234 | 232 | 228 | 228 |
| unemployment 15-74 | 227 | 223 | 220 | 217 | 239 | 234 | 231 | 228 | 217 |
| unemployment 20-64 | 224 | 220 | 217 | 214 | 238 | 233 | 230 | 227 | 214 |

### Population values filled from an old code (fill_flag = filled_from_old_code)

- EL51 2011: 611573.0 copied from old code EL11
- EL52 2011: 1925437.0 copied from old code EL12
- EL53 2011: 285899.0 copied from old code EL13
- EL54 2011: 346503.0 copied from old code EL21
- EL61 2011: 747690.0 copied from old code EL14
- EL62 2011: 209221.0 copied from old code EL22
- EL63 2011: 690904.0 copied from old code EL23
- EL64 2011: 561693.0 copied from old code EL24
- EL65 2011: 589602.0 copied from old code EL25

### Member sets used by file for the merged units (rows with a value)

| unit | file | members_used (years) |
|---|---|---|
| NL31+NL33 | employment | NL31+NL33 (1999-2018); NL35+NL36 (2019-2025) |
| NL31+NL33 | unemp15-74 | NL31+NL33 (1999-2018); NL35+NL36 (2019-2025) |
| NL31+NL33 | unemp20-64 | NL31+NL33 (1999-2018); NL35+NL36 (2019-2025) |
| NL31+NL33 | population | NL31+NL33 (2000-2023); NL35+NL36 (2024-2025) |
| NL31+NL33 | GDP | NL35+NL36 (2000-2024) |
| PT16+PT18 | employment | PT16+PT18 (1999-2018); PT19+PT1C+PT1D (2019-2025) |
| PT16+PT18 | unemp15-74 | PT16+PT18 (1999-2018); PT19+PT1C+PT1D (2019-2025) |
| PT16+PT18 | unemp20-64 | PT16+PT18 (1999-2018); PT19+PT1C+PT1D (2019-2025) |
| PT16+PT18 | population | PT16+PT18 (2000-2023); PT19+PT1C+PT1D (2024-2025) |
| PT16+PT18 | GDP | PT19+PT1C+PT1D (2000-2024) |
| PT17 | employment | PT17 (1999-2018); PT1A+PT1B (2019-2025) |
| PT17 | unemp15-74 | PT17 (1999-2018); PT1A+PT1B (2019-2025) |
| PT17 | unemp20-64 | PT17 (1999-2018); PT1A+PT1B (2019-2025) |
| PT17 | population | PT17 (2000-2023); PT1A+PT1B (2024-2025) |
| PT17 | GDP | PT1A+PT1B (2000-2024) |

### Note on member sets

- Outcome files use the 2016-code set up to 2018 and the 2024-code set from 2019; population and GDP use the 2024-code set in every year (the sum of the new members is the same territory as the old pair, tested in 2f: identical population 2017-2022). The set is therefore not literally the same code list in every file for 2000-2018, but the same territory.

### GDP 2019: units where X differs from the GDP file (rounding)

| unit | X file | GDP file | X - file |
|---|---|---|---|
| NL31+NL33 | 41786 | 41786.4 | -0.4 |
| PT16+PT18 | 21293 | 21293.9 | -0.9 |
| PT17 | 32074 | 32074.7 | -0.7 |

### Units with a missing or zero X value (12 units)

| unit | country | github_contributors | so_active_2019 | excess_github | excess_so | missing_reason |
|---|---|---|---|---|---|---|
| ES63 | ES |  | 1 |  | -0.761 | GitHub: not in Wachs file (small/remote region) |
| ES64 | ES |  | 2 |  | 0.3277 | GitHub: not in Wachs file (small/remote region) |
| FI20 | FI | 8 | 0 | 1.9189 |  | Stack Overflow: no users placed in unit |
| FRY1 | FR |  | 0 |  |  | GitHub: not in Wachs file (small/remote region); Stack Overflow: no users placed in unit |
| FRY2 | FR | 7 | 0 | -1.0658 |  | Stack Overflow: no users placed in unit |
| FRY3 | FR | 1 | 0 | -2.2834 |  | Stack Overflow: no users placed in unit |
| FRY4 | FR | 4 | 0 | -2.8607 |  | Stack Overflow: no users placed in unit |
| FRY5 | FR |  | 0 |  |  | GitHub: not in Wachs file (small/remote region); Stack Overflow: no users placed in unit |
| HR02 | HR |  | 60 |  | 1.2137 | GitHub: HR04 (2016) split into HR02+HR05+HR06, not separable |
| HR05 | HR |  | 326 |  | 2.0403 | GitHub: HR04 (2016) split into HR02+HR05+HR06, not separable |
| HR06 | HR |  | 29 |  | 0.3831 | GitHub: HR04 (2016) split into HR02+HR05+HR06, not separable |
| PT20 | PT |  | 5 |  | -0.4146 | GitHub: not in Wachs file (small/remote region) |

### Flags per year, employment 15-64 (units with a value; b/u/d = any flag string containing the letter)

| year | units with value | no flag | b | u | d | exact flag strings |
|---|---|---|---|---|---|---|
| 2017 | 240 | 220 | 19 | 1 | 0 | b=19; u=1 |
| 2019 | 240 | 216 | 23 | 1 | 0 | b=23; u=1 |
| 2020 | 240 | 200 | 38 | 2 | 0 | b=38; u=2 |
| 2021 | 239 | 0 | 239 | 2 | 45 | b=193; bd=44; bdu=1; bu=1 |
| 2022 | 239 | 193 | 0 | 2 | 45 | d=44; du=1; u=1 |

### Units without a value, employment 15-64

- 2017 (0): none
- 2019 (0): none
- 2020 (0): none
- 2022 (1): FRY5 [no_data]

### Units with a break flag `b` in 2017, 2018, 2019, 2020 or 2022, employment 15-64 (* = planned robustness drop; 2021 excluded: nearly all values carry b)

| country | units | units with b | unit (years with b) |
|---|---|---|---|
| AT | 9 | 0 | - |
| BE | 11 | 11 | BE10 (2017); BE21 (2017); BE22 (2017); BE23 (2017); BE24 (2017); BE25 (2017); BE31 (2017); BE32 (2017); BE33 (2017); BE34 (2017); BE35 (2017) |
| BG * | 6 | 6 | BG31 (2019); BG32 (2019); BG33 (2019); BG34 (2019); BG41 (2019); BG42 (2019) |
| CY | 1 | 0 | - |
| CZ | 8 | 0 | - |
| DE * | 38 | 38 | DE11 (2020); DE12 (2020); DE13 (2020); DE14 (2020); DE21 (2020); DE22 (2020); DE23 (2020); DE24 (2020); DE25 (2020); DE26 (2020); DE27 (2020); DE30 (2020); DE40 (2020); DE50 (2020); DE60 (2020); DE71 (2020); DE72 (2020); DE73 (2020); DE80 (2020); DE91 (2020); DE92 (2020); DE93 (2020); DE94 (2020); DEA1 (2020); DEA2 (2020); DEA3 (2020); DEA4 (2020); DEA5 (2020); DEB1 (2020); DEB2 (2020); DEB3 (2020); DEC0 (2020); DED2 (2020); DED4 (2020); DED5 (2020); DEE0 (2020); DEF0 (2020); DEG0 (2020) |
| DK | 5 | 5 | DK01 (2017); DK02 (2017); DK03 (2017); DK04 (2017); DK05 (2017) |
| EE | 1 | 0 | - |
| EL | 13 | 0 | - |
| ES * | 19 | 0 | - |
| FI | 5 | 0 | - |
| FR * | 27 | 0 | - |
| HR | 4 | 0 | - |
| HU | 8 | 8 | HU11 (2018); HU12 (2018); HU21 (2018); HU22 (2018); HU23 (2018); HU31 (2018); HU32 (2018); HU33 (2018) |
| IE | 3 | 3 | IE04 (2017); IE05 (2017); IE06 (2017) |
| IT | 21 | 21 | ITC1 (2018); ITC2 (2018); ITC3 (2018); ITC4 (2018); ITF1 (2018); ITF2 (2018); ITF3 (2018); ITF4 (2018); ITF5 (2018); ITF6 (2018); ITG1 (2018); ITG2 (2018); ITH1 (2018); ITH2 (2018); ITH3 (2018); ITH4 (2018); ITH5 (2018); ITI1 (2018); ITI2 (2018); ITI3 (2018); ITI4 (2018) |
| LT | 2 | 0 | - |
| LU | 1 | 0 | - |
| LV | 1 | 0 | - |
| MT | 1 | 0 | - |
| NL | 11 | 0 | - |
| PL * | 17 | 17 | PL21 (2019); PL22 (2019); PL41 (2019); PL42 (2019); PL43 (2019); PL51 (2019); PL52 (2019); PL61 (2019); PL62 (2019); PL63 (2019); PL71 (2019); PL72 (2019); PL81 (2019); PL82 (2019); PL84 (2019); PL91 (2019); PL92 (2019) |
| PT | 6 | 0 | - |
| RO | 8 | 0 | - |
| SE | 8 | 8 | SE11 (2018); SE12 (2018); SE21 (2018); SE22 (2018); SE23 (2018); SE31 (2018); SE32 (2018); SE33 (2018) |
| SI | 2 | 0 | - |
| SK | 4 | 0 | - |

### Break robustness employment 15-64: units with `b` in 2019, 2020 or 2022

- units with b in 2019/2020/2022: 61 (in DE/PL/BG/FR/ES: 61; in other countries: 0)
- outside the five countries: none
- units with a `d` flag (definition differs) in 2021-2025: 46 (['ES', 'FR'])

### Flags per year, unemployment 15-74 (units with a value; b/u/d = any flag string containing the letter)

| year | units with value | no flag | b | u | d | exact flag strings |
|---|---|---|---|---|---|---|
| 2017 | 239 | 219 | 19 | 1 | 0 | b=19; u=1 |
| 2019 | 239 | 214 | 23 | 4 | 0 | b=21; bu=2; u=2 |
| 2020 | 228 | 195 | 28 | 16 | 0 | b=17; bu=11; u=5 |
| 2021 | 236 | 0 | 236 | 17 | 45 | b=175; bd=44; bdu=1; bu=16 |
| 2022 | 234 | 169 | 0 | 21 | 45 | d=44; du=1; u=20 |

### Units without a value, unemployment 15-74

- 2017 (1): FI20 [NUTS2_value_missing]
- 2019 (1): FI20 [NUTS2_value_missing]
- 2020 (12): DE22 [NUTS2_value_missing], DE23 [NUTS2_value_missing], DE24 [NUTS2_value_missing], DE26 [NUTS2_value_missing], DE50 [NUTS2_value_missing], DE73 [NUTS2_value_missing], DEB1 [NUTS2_value_missing], DEB2 [NUTS2_value_missing], DEC0 [NUTS2_value_missing], DED4 [NUTS2_value_missing], FI20 [NUTS2_value_missing], PL43 [NUTS2_value_missing]
- 2022 (6): DE22 [NUTS2_value_missing], DE23 [NUTS2_value_missing], DEB2 [NUTS2_value_missing], FI20 [NUTS2_value_missing], FRY5 [no_data], PL43 [NUTS2_value_missing]

### Units with a break flag `b` in 2017, 2018, 2019, 2020 or 2022, unemployment 15-74 (* = planned robustness drop; 2021 excluded: nearly all values carry b)

| country | units | units with b | unit (years with b) |
|---|---|---|---|
| AT | 9 | 0 | - |
| BE | 11 | 11 | BE10 (2017); BE21 (2017); BE22 (2017); BE23 (2017); BE24 (2017); BE25 (2017); BE31 (2017); BE32 (2017); BE33 (2017); BE34 (2017); BE35 (2017) |
| BG * | 6 | 6 | BG31 (2019); BG32 (2019); BG33 (2019); BG34 (2019); BG41 (2019); BG42 (2019) |
| CY | 1 | 0 | - |
| CZ | 8 | 0 | - |
| DE * | 38 | 28 | DE11 (2020); DE12 (2020); DE13 (2020); DE14 (2020); DE21 (2020); DE25 (2020); DE27 (2020); DE30 (2020); DE40 (2020); DE60 (2020); DE71 (2020); DE72 (2020); DE80 (2020); DE91 (2020); DE92 (2020); DE93 (2020); DE94 (2020); DEA1 (2020); DEA2 (2020); DEA3 (2020); DEA4 (2020); DEA5 (2020); DEB3 (2020); DED2 (2020); DED5 (2020); DEE0 (2020); DEF0 (2020); DEG0 (2020) |
| DK | 5 | 5 | DK01 (2017); DK02 (2017); DK03 (2017); DK04 (2017); DK05 (2017) |
| EE | 1 | 0 | - |
| EL | 13 | 0 | - |
| ES * | 19 | 0 | - |
| FI | 5 | 0 | - |
| FR * | 27 | 0 | - |
| HR | 4 | 0 | - |
| HU | 8 | 8 | HU11 (2018); HU12 (2018); HU21 (2018); HU22 (2018); HU23 (2018); HU31 (2018); HU32 (2018); HU33 (2018) |
| IE | 3 | 3 | IE04 (2017); IE05 (2017); IE06 (2017) |
| IT | 21 | 21 | ITC1 (2018); ITC2 (2018); ITC3 (2018); ITC4 (2018); ITF1 (2018); ITF2 (2018); ITF3 (2018); ITF4 (2018); ITF5 (2018); ITF6 (2018); ITG1 (2018); ITG2 (2018); ITH1 (2018); ITH2 (2018); ITH3 (2018); ITH4 (2018); ITH5 (2018); ITI1 (2018); ITI2 (2018); ITI3 (2018); ITI4 (2018) |
| LT | 2 | 0 | - |
| LU | 1 | 0 | - |
| LV | 1 | 0 | - |
| MT | 1 | 0 | - |
| NL | 11 | 0 | - |
| PL * | 17 | 17 | PL21 (2019); PL22 (2019); PL41 (2019); PL42 (2019); PL43 (2019); PL51 (2019); PL52 (2019); PL61 (2019); PL62 (2019); PL63 (2019); PL71 (2019); PL72 (2019); PL81 (2019); PL82 (2019); PL84 (2019); PL91 (2019); PL92 (2019) |
| PT | 6 | 0 | - |
| RO | 8 | 0 | - |
| SE | 8 | 8 | SE11 (2018); SE12 (2018); SE21 (2018); SE22 (2018); SE23 (2018); SE31 (2018); SE32 (2018); SE33 (2018) |
| SI | 2 | 0 | - |
| SK | 4 | 0 | - |

### Break robustness unemployment 15-74: units with `b` in 2019, 2020 or 2022

- units with b in 2019/2020/2022: 51 (in DE/PL/BG/FR/ES: 51; in other countries: 0)
- outside the five countries: none
- units with a `d` flag (definition differs) in 2021-2025: 46 (['ES', 'FR'])

### Flags per year, unemployment 20-64 (units with a value; b/u/d = any flag string containing the letter)

| year | units with value | no flag | b | u | d | exact flag strings |
|---|---|---|---|---|---|---|
| 2017 | 239 | 219 | 19 | 1 | 0 | b=19; u=1 |
| 2019 | 238 | 212 | 23 | 5 | 0 | b=21; bu=2; u=3 |
| 2020 | 225 | 194 | 25 | 16 | 0 | b=15; bu=10; u=6 |
| 2021 | 235 | 0 | 235 | 17 | 45 | b=174; bd=44; bdu=1; bu=16 |
| 2022 | 233 | 163 | 0 | 26 | 45 | d=44; du=1; u=25 |

### Units without a value, unemployment 20-64

- 2017 (1): FI20 [NUTS2_value_missing]
- 2019 (2): DEB2 [NUTS2_value_missing], FI20 [NUTS2_value_missing]
- 2020 (15): DE22 [NUTS2_value_missing], DE23 [NUTS2_value_missing], DE24 [NUTS2_value_missing], DE26 [NUTS2_value_missing], DE27 [NUTS2_value_missing], DE50 [NUTS2_value_missing], DE72 [NUTS2_value_missing], DE73 [NUTS2_value_missing], DEB1 [NUTS2_value_missing], DEB2 [NUTS2_value_missing], DEC0 [NUTS2_value_missing], DED4 [NUTS2_value_missing], DED5 [NUTS2_value_missing], FI20 [NUTS2_value_missing], PL43 [NUTS2_value_missing]
- 2022 (7): DE22 [NUTS2_value_missing], DE23 [NUTS2_value_missing], DE73 [NUTS2_value_missing], DEB2 [NUTS2_value_missing], FI20 [NUTS2_value_missing], FRY5 [no_data], PL43 [NUTS2_value_missing]

### Units with a break flag `b` in 2017, 2018, 2019, 2020 or 2022, unemployment 20-64 (* = planned robustness drop; 2021 excluded: nearly all values carry b)

| country | units | units with b | unit (years with b) |
|---|---|---|---|
| AT | 9 | 0 | - |
| BE | 11 | 11 | BE10 (2017); BE21 (2017); BE22 (2017); BE23 (2017); BE24 (2017); BE25 (2017); BE31 (2017); BE32 (2017); BE33 (2017); BE34 (2017); BE35 (2017) |
| BG * | 6 | 6 | BG31 (2019); BG32 (2019); BG33 (2019); BG34 (2019); BG41 (2019); BG42 (2019) |
| CY | 1 | 0 | - |
| CZ | 8 | 0 | - |
| DE * | 38 | 25 | DE11 (2020); DE12 (2020); DE13 (2020); DE14 (2020); DE21 (2020); DE25 (2020); DE30 (2020); DE40 (2020); DE60 (2020); DE71 (2020); DE80 (2020); DE91 (2020); DE92 (2020); DE93 (2020); DE94 (2020); DEA1 (2020); DEA2 (2020); DEA3 (2020); DEA4 (2020); DEA5 (2020); DEB3 (2020); DED2 (2020); DEE0 (2020); DEF0 (2020); DEG0 (2020) |
| DK | 5 | 5 | DK01 (2017); DK02 (2017); DK03 (2017); DK04 (2017); DK05 (2017) |
| EE | 1 | 0 | - |
| EL | 13 | 0 | - |
| ES * | 19 | 0 | - |
| FI | 5 | 0 | - |
| FR * | 27 | 0 | - |
| HR | 4 | 0 | - |
| HU | 8 | 8 | HU11 (2018); HU12 (2018); HU21 (2018); HU22 (2018); HU23 (2018); HU31 (2018); HU32 (2018); HU33 (2018) |
| IE | 3 | 3 | IE04 (2017); IE05 (2017); IE06 (2017) |
| IT | 21 | 21 | ITC1 (2018); ITC2 (2018); ITC3 (2018); ITC4 (2018); ITF1 (2018); ITF2 (2018); ITF3 (2018); ITF4 (2018); ITF5 (2018); ITF6 (2018); ITG1 (2018); ITG2 (2018); ITH1 (2018); ITH2 (2018); ITH3 (2018); ITH4 (2018); ITH5 (2018); ITI1 (2018); ITI2 (2018); ITI3 (2018); ITI4 (2018) |
| LT | 2 | 0 | - |
| LU | 1 | 0 | - |
| LV | 1 | 0 | - |
| MT | 1 | 0 | - |
| NL | 11 | 0 | - |
| PL * | 17 | 17 | PL21 (2019); PL22 (2019); PL41 (2019); PL42 (2019); PL43 (2019); PL51 (2019); PL52 (2019); PL61 (2019); PL62 (2019); PL63 (2019); PL71 (2019); PL72 (2019); PL81 (2019); PL82 (2019); PL84 (2019); PL91 (2019); PL92 (2019) |
| PT | 6 | 0 | - |
| RO | 8 | 0 | - |
| SE | 8 | 8 | SE11 (2018); SE12 (2018); SE21 (2018); SE22 (2018); SE23 (2018); SE31 (2018); SE32 (2018); SE33 (2018) |
| SI | 2 | 0 | - |
| SK | 4 | 0 | - |

### Break robustness unemployment 20-64: units with `b` in 2019, 2020 or 2022

- units with b in 2019/2020/2022: 48 (in DE/PL/BG/FR/ES: 48; in other countries: 0)
- outside the five countries: none
- units with a `d` flag (definition differs) in 2021-2025: 46 (['ES', 'FR'])

### Every unit dropped from at least one sample, and why (26 units; outcome entries are year:source_level of the missing value; 2017 matters only for the placebo)

| unit | country | X issue | employment missing | unemp 15-74 missing | unemp 20-64 missing |
|---|---|---|---|---|---|
| DE22 | DE | - | - | 2020:NUTS2_value_missing, 2022:NUTS2_value_missing | 2020:NUTS2_value_missing, 2022:NUTS2_value_missing |
| DE23 | DE | - | - | 2020:NUTS2_value_missing, 2022:NUTS2_value_missing | 2020:NUTS2_value_missing, 2022:NUTS2_value_missing |
| DE24 | DE | - | - | 2020:NUTS2_value_missing | 2020:NUTS2_value_missing |
| DE26 | DE | - | - | 2020:NUTS2_value_missing | 2020:NUTS2_value_missing |
| DE27 | DE | - | - | - | 2020:NUTS2_value_missing |
| DE50 | DE | - | - | 2020:NUTS2_value_missing | 2020:NUTS2_value_missing |
| DE72 | DE | - | - | - | 2020:NUTS2_value_missing |
| DE73 | DE | - | - | 2020:NUTS2_value_missing | 2020:NUTS2_value_missing, 2022:NUTS2_value_missing |
| DEB1 | DE | - | - | 2020:NUTS2_value_missing | 2020:NUTS2_value_missing |
| DEB2 | DE | - | - | 2020:NUTS2_value_missing, 2022:NUTS2_value_missing | 2019:NUTS2_value_missing, 2020:NUTS2_value_missing, 2022:NUTS2_value_missing |
| DEC0 | DE | - | - | 2020:NUTS2_value_missing | 2020:NUTS2_value_missing |
| DED4 | DE | - | - | 2020:NUTS2_value_missing | 2020:NUTS2_value_missing |
| DED5 | DE | - | - | - | 2020:NUTS2_value_missing |
| ES63 | ES | GitHub: blank | - | - | - |
| ES64 | ES | GitHub: blank | - | - | - |
| FI20 | FI | SO: no users | - | 2017:NUTS2_value_missing, 2019:NUTS2_value_missing, 2020:NUTS2_value_missing, 2022:NUTS2_value_missing | 2017:NUTS2_value_missing, 2019:NUTS2_value_missing, 2020:NUTS2_value_missing, 2022:NUTS2_value_missing |
| FRY1 | FR | SO: no users; GitHub: blank | - | - | - |
| FRY2 | FR | SO: no users | - | - | - |
| FRY3 | FR | SO: no users | - | - | - |
| FRY4 | FR | SO: no users | - | - | - |
| FRY5 | FR | SO: no users; GitHub: blank | 2022:no_data | 2022:no_data | 2022:no_data |
| HR02 | HR | GitHub: blank | - | - | - |
| HR05 | HR | GitHub: blank | - | - | - |
| HR06 | HR | GitHub: blank | - | - | - |
| PL43 | PL | - | - | 2020:NUTS2_value_missing, 2022:NUTS2_value_missing | 2020:NUTS2_value_missing, 2022:NUTS2_value_missing |
| PT20 | PT | GitHub: blank | - | - | - |

### Countries per analysis sample: units, countries, countries with >= 2 units, countries with exactly 1 unit (add nothing to a within-country comparison)

| outcome | X | window | units | countries | countries >= 2 units | countries with 1 unit |
|---|---|---|---|---|---|---|
| employment 15-64 | SO | 2019+2020+2022 | 234 | 27 | 22 | CY, EE, LU, LV, MT |
| employment 15-64 | SO | placebo 2017+2019 | 234 | 27 | 22 | CY, EE, LU, LV, MT |
| employment 15-64 | GitHub | 2019+2020+2022 | 232 | 27 | 21 | CY, EE, HR, LU, LV, MT |
| employment 15-64 | GitHub | placebo 2017+2019 | 232 | 27 | 21 | CY, EE, HR, LU, LV, MT |
| employment 15-64 | both | 2019+2020+2022 | 228 | 27 | 21 | CY, EE, HR, LU, LV, MT |
| employment 15-64 | both | placebo 2017+2019 | 228 | 27 | 21 | CY, EE, HR, LU, LV, MT |
| unemployment 15-74 | SO | 2019+2020+2022 | 223 | 27 | 22 | CY, EE, LU, LV, MT |
| unemployment 15-74 | SO | placebo 2017+2019 | 234 | 27 | 22 | CY, EE, LU, LV, MT |
| unemployment 15-74 | GitHub | 2019+2020+2022 | 220 | 27 | 21 | CY, EE, HR, LU, LV, MT |
| unemployment 15-74 | GitHub | placebo 2017+2019 | 231 | 27 | 21 | CY, EE, HR, LU, LV, MT |
| unemployment 15-74 | both | 2019+2020+2022 | 217 | 27 | 21 | CY, EE, HR, LU, LV, MT |
| unemployment 15-74 | both | placebo 2017+2019 | 228 | 27 | 21 | CY, EE, HR, LU, LV, MT |
| unemployment 20-64 | SO | 2019+2020+2022 | 220 | 27 | 22 | CY, EE, LU, LV, MT |
| unemployment 20-64 | SO | placebo 2017+2019 | 233 | 27 | 22 | CY, EE, LU, LV, MT |
| unemployment 20-64 | GitHub | 2019+2020+2022 | 217 | 27 | 21 | CY, EE, HR, LU, LV, MT |
| unemployment 20-64 | GitHub | placebo 2017+2019 | 230 | 27 | 21 | CY, EE, HR, LU, LV, MT |
| unemployment 20-64 | both | 2019+2020+2022 | 214 | 27 | 21 | CY, EE, HR, LU, LV, MT |
| unemployment 20-64 | both | placebo 2017+2019 | 227 | 27 | 21 | CY, EE, HR, LU, LV, MT |

### Robustness sample (DE, PL, BG, FR, ES dropped), window 2019+2020+2022

| outcome | X | units | countries | countries >= 2 units | countries with 1 unit |
|---|---|---|---|---|---|
| employment 15-64 | SO | 132 | 22 | 17 | CY, EE, LU, LV, MT |
| employment 15-64 | GitHub | 129 | 22 | 16 | CY, EE, HR, LU, LV, MT |
| employment 15-64 | both | 128 | 22 | 16 | CY, EE, HR, LU, LV, MT |
| unemployment 15-74 | SO | 132 | 22 | 17 | CY, EE, LU, LV, MT |
| unemployment 15-74 | GitHub | 128 | 22 | 16 | CY, EE, HR, LU, LV, MT |
| unemployment 15-74 | both | 128 | 22 | 16 | CY, EE, HR, LU, LV, MT |
| unemployment 20-64 | SO | 132 | 22 | 17 | CY, EE, LU, LV, MT |
| unemployment 20-64 | GitHub | 128 | 22 | 16 | CY, EE, HR, LU, LV, MT |
| unemployment 20-64 | both | 128 | 22 | 16 | CY, EE, HR, LU, LV, MT |

### Units per country in the 240

- AT 9, BE 11, BG 6, CY 1, CZ 8, DE 38, DK 5, EE 1, EL 13, ES 19, FI 5, FR 27, HR 4, HU 8, IE 3, IT 21, LT 2, LU 1, LV 1, MT 1, NL 11, PL 17, PT 6, RO 8, SE 8, SI 2, SK 4; countries with 1 unit in the key: CY, EE, LU, LV, MT

### Largest 10 absolute changes 2019 to 2020, employment 15-64

| unit | country | 2019 | 2020 | change | flag 2019 | flag 2020 |
|---|---|---|---|---|---|---|
| EL42 | EL | 60.5 | 53.6 | -6.9 | - | - |
| ES53 | ES | 67.6 | 61.9 | -5.7 | - | - |
| EL43 | EL | 61.8 | 56.4 | -5.4 | - | - |
| DE72 | DE | 73.7 | 69.3 | -4.4 | - | b |
| EL62 | EL | 59.8 | 55.6 | -4.2 | - | - |
| DEB2 | DE | 79.6 | 75.4 | -4.2 | - | b |
| ES70 | ES | 57.2 | 53.1 | -4.1 | - | - |
| PT15 | PT | 72.7 | 68.9 | -3.8 | - | - |
| DE93 | DE | 77.7 | 74.1 | -3.6 | - | b |
| ES22 | ES | 68.0 | 64.9 | -3.1 | - | - |

### Largest 10 absolute changes 2020 to 2022, employment 15-64

| unit | country | 2020 | 2022 | change | flag 2020 | flag 2022 |
|---|---|---|---|---|---|---|
| RO21 | RO | 72.5 | 63.0 | -9.5 | - | - |
| NL11 | NL | 72.0 | 80.0 | 8.0 | - | - |
| FRF2 | FR | 58.6 | 66.5 | 7.9 | - | d |
| RO41 | RO | 64.4 | 57.1 | -7.3 | - | - |
| ES53 | ES | 61.9 | 68.6 | 6.7 | - | d |
| DE72 | DE | 69.3 | 75.8 | 6.5 | b | - |
| NL13 | NL | 76.1 | 82.6 | 6.5 | - | - |
| EL64 | EL | 54.5 | 60.8 | 6.3 | - | - |
| ES70 | ES | 53.1 | 59.0 | 5.9 | - | d |
| IE04 | IE | 66.7 | 72.4 | 5.7 | - | - |

### Largest 10 absolute changes 2019 to 2020, unemployment 15-74

| unit | country | 2019 | 2020 | change | flag 2019 | flag 2020 |
|---|---|---|---|---|---|---|
| EL43 | EL | 11.7 | 17.3 | 5.6 | - | - |
| EL53 | EL | 24.6 | 19.7 | -4.9 | - | - |
| ES53 | ES | 11.8 | 16.1 | 4.3 | - | - |
| FRY4 | FR | 21.3 | 17.4 | -3.9 | - | - |
| EL62 | EL | 12.4 | 16.0 | 3.6 | - | - |
| ES64 | ES | 27.0 | 23.7 | -3.3 | - | - |
| FRY3 | FR | 19.3 | 16.1 | -3.2 | - | - |
| FRY1 | FR | 20.6 | 17.5 | -3.1 | - | - |
| EL42 | EL | 13.7 | 16.7 | 3.0 | - | - |
| EL30 | EL | 16.9 | 14.1 | -2.8 | - | - |

### Largest 10 absolute changes 2020 to 2022, unemployment 15-74

| unit | country | 2020 | 2022 | change | flag 2020 | flag 2022 |
|---|---|---|---|---|---|---|
| EL63 | EL | 21.6 | 12.6 | -9.0 | - | - |
| EL42 | EL | 16.7 | 10.7 | -6.0 | - | - |
| BG31 | BG | 12.7 | 6.8 | -5.9 | - | - |
| ES53 | ES | 16.1 | 10.6 | -5.5 | - | d |
| EL64 | EL | 19.3 | 13.8 | -5.5 | - | - |
| ES63 | ES | 24.5 | 30.0 | 5.5 | - | d |
| ITF6 | IT | 19.9 | 14.6 | -5.3 | - | - |
| EL43 | EL | 17.3 | 12.1 | -5.2 | - | - |
| EL41 | EL | 16.5 | 11.5 | -5.0 | - | - |
| ES70 | ES | 22.6 | 17.6 | -5.0 | - | d |

### Largest 10 absolute changes 2019 to 2020, unemployment 20-64

| unit | country | 2019 | 2020 | change | flag 2019 | flag 2020 |
|---|---|---|---|---|---|---|
| EL43 | EL | 11.4 | 17.4 | 6.0 | - | - |
| EL53 | EL | 24.6 | 19.9 | -4.7 | - | - |
| ES53 | ES | 11.4 | 15.7 | 4.3 | - | - |
| FRY3 | FR | 19.3 | 15.6 | -3.7 | - | - |
| FRY4 | FR | 20.7 | 17.0 | -3.7 | - | - |
| EL62 | EL | 12.5 | 16.0 | 3.5 | - | - |
| FRY1 | FR | 20.6 | 17.5 | -3.1 | - | - |
| ES64 | ES | 26.1 | 23.0 | -3.1 | - | - |
| EL42 | EL | 13.7 | 16.6 | 2.9 | - | - |
| FRC2 | FR | 8.0 | 5.1 | -2.9 | - | - |

### Largest 10 absolute changes 2020 to 2022, unemployment 20-64

| unit | country | 2020 | 2022 | change | flag 2020 | flag 2022 |
|---|---|---|---|---|---|---|
| EL63 | EL | 21.6 | 12.0 | -9.6 | - | - |
| EL42 | EL | 16.6 | 10.8 | -5.8 | - | - |
| EL64 | EL | 19.3 | 13.6 | -5.7 | - | - |
| BG31 | BG | 12.5 | 6.9 | -5.6 | - | - |
| EL43 | EL | 17.4 | 12.0 | -5.4 | - | - |
| ES53 | ES | 15.7 | 10.3 | -5.4 | - | d |
| EL41 | EL | 16.5 | 11.2 | -5.3 | - | - |
| ITF6 | IT | 20.0 | 14.8 | -5.2 | - | - |
| ES70 | ES | 22.4 | 17.5 | -4.9 | - | d |
| EL54 | EL | 18.2 | 13.4 | -4.8 | - | - |

### Script references to files that do not exist (file names found in script text; f-string fragments such as `_sdmx.csv` skipped)

| script | file name in script | status | where it would have to be |
|---|---|---|---|
| download_unemployment.py | unemployment_nuts2_2019_2022.csv | not in the project | claudecode\data_clean\unemployment_nuts2_2019_2022.csv (script reads ROOT.parent / 'claudecode' / 'data_clean' / ...) |
| verify_task4.py | unemployment_nuts2_2019_2022.csv | not in the project | claudecode\data_clean\unemployment_nuts2_2019_2022.csv (script reads ROOT.parent / 'claudecode' / 'data_clean' / ...) |
| verify_tasks_1_2.py | isoc_r_broad_h.csv | not in the project | Data_for_new_question\data\data_raw\isoc_r_broad_h.csv |
| verify_tasks_1_2.py | isoc_r_broad_h.sdmx.csv | not in the project | Data_for_new_question\data\data_raw\originals\isoc_r_broad_h_sdmx.csv (current naming is '_sdmx', the script says '.sdmx') |
| verify_tasks_1_2.py | isoc_r_iuse_i.csv | not in the project | Data_for_new_question\data\data_raw\isoc_r_iuse_i.csv |
| verify_tasks_1_2.py | isoc_r_iuse_i.sdmx.csv | not in the project | Data_for_new_question\data\data_raw\originals\isoc_r_iuse_i_sdmx.csv (current naming is '_sdmx', the script says '.sdmx') |
| verify_tasks_1_2.py | isoc_r_iuse_i_mapped_to_240_units.csv | not in the project | Data_for_new_question\data\data_processed\isoc_r_iuse_i_mapped_to_240_units.csv |

### Scripts with a location guard on the folder name `claudecode` (they stop before doing anything when started from `scripts`)

| script | line | guard code |
|---|---|---|
| download_eurostat.py | 71 | if parts[-1] != "claudecode" or parts[-2] != "project csv's and dataset": |
| extract_htec.py | 25 | if BASE.name.lower() != "claudecode": |
| profile_htec.py | 52 | if BASE.name.lower() != "claudecode": |
| verify_task3.py | 16 | if not cwd.endswith("\\claudecode"): |
| verify_task3_gdp.py | 15 | if not cwd.endswith("\\claudecode"): |

### Script references to folders

| script | folder | status |
|---|---|---|
| build_task4_summary.py | data_processed | exists |
| build_task4_summary.py | keys | exists |
| download_eurostat.py | claudecode | exists but EMPTY |
| download_eurostat.py | raw_original | MISSING |
| download_unemployment.py | claudecode | exists but EMPTY |
| download_unemployment.py | data_clean | MISSING |
| download_unemployment.py | data_processed | exists |
| download_unemployment.py | data_raw | exists |
| download_unemployment.py | keys | exists |
| download_unemployment.py | originals | exists |
| extract_htec.py | claudecode | exists but EMPTY |
| extract_htec.py | data_raw | exists |
| profile_htec.py | claudecode | exists but EMPTY |
| profile_htec.py | data_raw | exists |
| verify_task3.py | claudecode | exists but EMPTY |
| verify_task3.py | data_processed | exists |
| verify_task3.py | data_raw | exists |
| verify_task3.py | keys | exists |
| verify_task3.py | originals | exists |
| verify_task3_gdp.py | claudecode | exists but EMPTY |
| verify_task3_gdp.py | data_processed | exists |
| verify_task3_gdp.py | data_raw | exists |
| verify_task3_gdp.py | keys | exists |
| verify_task4.py | claudecode | exists but EMPTY |
| verify_task4.py | data_clean | MISSING |
| verify_task4.py | data_processed | exists |
| verify_task4.py | data_raw | exists |
| verify_task4.py | keys | exists |
| verify_task4.py | originals | exists |
| verify_tasks_1_2.py | data_interim | exists |
| verify_tasks_1_2.py | data_processed | exists |
| verify_tasks_1_2.py | data_raw | exists |
| verify_tasks_1_2.py | keys | exists |
| verify_tasks_1_2.py | originals | exists |

- `claudecode` folder contents: EMPTY

### File names given in the brief versus what exists

| name in brief | status | closest existing file |
|---|---|---|
| lfst_r_lfe2emprt_employment.csv | NOT FOUND | data\data_raw\originals\lfst_r_lfe2emprt_sdmx.csv, data\data_raw\lfst_r_lfe2emprt.csv |
| nama_10r_GDP.csv | NOT FOUND | data\data_raw\nama_10r_2gdp.csv, data\data_raw\optional\nama_10r_2gvagr.csv |
| htec_emp_reg2_hightech_jobs.csv | NOT FOUND | data\data_raw\htec_emp_reg2.csv, data\data_interim\htec_extract.csv |

## Interpretation notes

- Weighted means compared at 0.001; direct copies exactly; population weights from `demo_r_pjangroup` (sex T, age TOTAL).
- `excess_*` recomputed as the standardised residual (sample sd, ddof 1) of an OLS of ln(count) on ln(population 2019) and ln(GDP per head 2019), estimated separately for each platform on units with count > 0. This regression is used only to check the file.
- 'Placebo' sample = units with an outcome value in both 2017 and 2019 (2017-2019 change). 'All 3' = value in 2019, 2020 and 2022.
- No master table was built; the joins in check 6 are held in memory only.
