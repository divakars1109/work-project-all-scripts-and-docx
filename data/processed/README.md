# Processed data

| File | What it is |
|---|---|
| `employment_rate_y15_64_240_units.csv` | Employment rate, ages 15-64, 240 analysis units |
| `population_240_units.csv` | Population on 1 January, 240 units |
| `gdp_pps_per_inhabitant_240_units.csv` | GDP per inhabitant (PPS), 240 units |
| `master_table_v3_240_units.csv` | The table the statistics notebook reads. Contains six columns from Moughit's work: `z_so`, `z_github`, `group_so`, `so_active_2019`, `github_contributors`, `missing_reason` |
| `programming_capacity_2019_240_units.csv` | **Moughit's work** (programming capacity, 2019). Not read by the script or the notebook |

These are the earlier files. `01_prepared_data.py` writes its own copies to `01_prepared_output/` for comparison and never changes the files here.
