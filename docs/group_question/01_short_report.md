# Data preparation: comparison with the earlier files

## Result

`python 01_prepared_data.py` reproduces the three NUTS keys and the three 240-unit files exactly. The master table (without the six programming-capacity columns) differs in **4 cells**.

| File (in `data/`) | Rows x columns | Differing cells | Result |
|---|---|---|---|
| `processed/employment_rate_y15_64_240_units.csv` | 6480 x 8 | 0 | PASS |
| `processed/population_240_units.csv` | 6240 x 7 | 0 | PASS |
| `processed/gdp_pps_per_inhabitant_240_units.csv` | 6000 x 7 | 0 | PASS |
| `processed/master_table_v3_240_units.csv`, 15 columns | 240 x 15 | 4 of 3600 | FAIL |
| `keys/nuts2_2021_eu27_region_list.csv` | 242 x 13 | 0 | PASS |
| `keys/crosswalk_nuts2016_to_2021.csv` | 240 x 6 | 0 | PASS |
| `keys/crosswalk_nuts2024_to_2021.csv` | 244 x 6 | 0 | PASS |

Cells are compared as stored text. The keys, mapping and master table are reconstructed, and some text and layout were taken from the earlier files, so a PASS is not an independent check (see `01_classification_report.md`).

## The 4 differing cells

| Unit | Column | Earlier master table | Script |
|---|---|---|---|
| `NL31+NL33` | `gdp_pps_per_inhabitant_2019` | 41786 | 41786.4 |
| `PT16+PT18` | `gdp_pps_per_inhabitant_2019` | 21293 | 21293.9 |
| `PT16+PT18` | `ln_gdp` | 9.9661 | 9.9662 |
| `PT17` | `gdp_pps_per_inhabitant_2019` | 32074 | 32074.7 |

The GDP file has the decimals. They are cut off (not rounded) in the programming-capacity file, and the earlier master table carries the cut values; `ln_gdp` is the log of the cut value. The code that cut them was not found. No data were changed to force a match, and the effect on the statistical results has not been measured.

## If the data are downloaded again

Tested on 2 December 2026. A run on new downloads gives identical keys and GDP, but changes 48 population cells, 8 employment cells and 6 master cells (`emp_2022`, `recovery`, `net` for `PT16+PT18` and `PT17`). Use the stored files in `data/raw/`.

## Other points

- The population and GDP raw files have no Eurostat flags.
- Merged units' employment is weighted by population of all ages (an approximation).
- The region list still says the Greek 2011 population fill is "Not yet applied"; it is applied.
