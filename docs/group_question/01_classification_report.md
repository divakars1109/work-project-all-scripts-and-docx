# Data preparation: where each step comes from

Group question: *Did EU NUTS 2 regions with excess programming capacity cope better with COVID-19?*

- **Original code:** download and reshaping of employment, population and GDP, and the download of the NUTS workbooks.
- **Reconstructed:** the NUTS keys, the mapping to the 240 units (including the Greek 2011 population fill) and the master table. No saved original code was found for these.

## Steps in `01_prepared_data.py`

| Step | Status | Function (script lines) |
|---|---|---|
| Employment download | Original | `download_file` 166-186, `download_employment` 189-200 |
| Employment reshaping | Original | `clean_employment` 305-325 |
| Population and GDP download and reshaping | Original (earlier script of 28 September 2026) | `parse_jsonstat` 216-242, `download_json_table` 245-269 |
| NUTS workbook download | Original (earlier script of 28 September 2026) | `download_workbook` 203-213 |
| Region list: 242 regions, 240 units | Reconstructed | `build_region_list` 369-408 |
| 2016 to 2021 crosswalk | Reconstructed | `build_crosswalk_2016` 412-437 |
| 2024 to 2021 crosswalk | Reconstructed | `build_crosswalk_2024` 441-458 |
| Employment to 240 units | Reconstructed | `map_employment` 490-525 |
| Population to 240 units, Greek 2011 fill | Reconstructed | `map_population` 529-553 |
| GDP to 240 units | Reconstructed | `map_gdp` 557-598 |
| Master table | Reconstructed | `build_master_table` 645-674 |
| Programming capacity | Waits for Moughit | `add_programming_capacity` 709-719 (not called) |

Reconstructed helper functions carry the same label in the script. The original scripts named in the code comments are not part of this repository.

## What the reconstruction is based on

Documented rules (group guide version 3, Task 1 and Task 3 summaries, download logs), with the project's checking scripts and a later mapping script as a reference for rules and file layouts. Those documents and scripts are not all in this repository.

A match with the earlier files is therefore **not an independent check** of the original method:

- Hand-written text in the keys (country names, `note`, `pop_gap_fix`, `related_code_2021`, `how_to_use`) was copied word for word from the earlier key files.
- Column order, number formats, blank rows, population years 2000-2025 and the use of 2021 codes before 2024 codes follow the earlier files and checkers.
- The lists of retired codes, Greek old codes and 2024 code sets come from the checkers.

Region codes and labels, coverage counts, rates, flags, populations and GDP values are computed from the Eurostat files.

## Master table columns

| Column(s) | Status |
|---|---|
| `analysis_unit`, `country_code`, `population_2019`, `gdp_pps_per_inhabitant_2019`, `ln_pop`, `ln_gdp` | Reconstructed |
| `emp_2019`, `emp_2020`, `emp_2022`, `shock`, `recovery`, `net`, `flag_emp_*` | Reconstructed |
| `z_so`, `z_github`, `group_so`, `so_active_2019`, `github_contributors`, `missing_reason` | Waits for Moughit; no code computing them is in this repository |
