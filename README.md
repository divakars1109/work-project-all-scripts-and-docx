# Programming capacity and COVID-19 resilience: group-question package

## The question and the design

**Did EU NUTS 2 regions with excess programming capacity cope better with COVID-19?** We study 240 analysis units across the EU27 (NUTS 2, 2021 version). "Excess programming capacity" means more programmers than expected from a region's population and income, measured with Stack Overflow users active in 2019; GitHub is used only to compare platforms. The outcome is the employment rate for ages 15-64: the change from 2019 to 2020 (shock) and from 2020 to 2022 (recovery). The regressions hold population and GDP per inhabitant (both 2019) constant and compare regions within the same country. The result is an association, not a cause.

## File map

| Path | What it is |
|---|---|
| `01_prepared_data.py` | Data preparation: import, clean, map, master table |
| `notebooks/02_stats_analysis.ipynb` | Statistics, from the master table to the verdict |
| `data/raw/` | Stored Eurostat files, with `CHECKSUMS.md` |
| `data/keys/` | List of 242 regions and 240 units; 2016 and 2024 crosswalks |
| `data/nuts_correspondence/` | Eurostat NUTS correspondence workbooks |
| `data/processed/` | Employment, population, GDP, master table and the programming-capacity file |
| `docs/group_question/` | Task summaries, check reports, download log, statistics logs, preparation reports |
| `requirements.txt` | Package versions |

## How to run

Python 3.14.7. From the repository folder:

```
pip install -r requirements.txt
python 01_prepared_data.py
```

The script writes to `01_prepared_output/` (not stored in the repository) and never changes anything under `data/`. It downloads an input only if the file is missing.

Then open `notebooks/02_stats_analysis.ipynb` in Jupyter or VS Code and run all cells. Or run it from the command line:

```
python -m jupyter nbconvert --to notebook --execute notebooks/02_stats_analysis.ipynb --output-dir 01_prepared_output --output 02_stats_analysis_executed.ipynb
```

The notebook reads `data/processed/master_table_v3_240_units.csv`, **not** the script's output.

## Pipeline

```
data/raw (employment, population, GDP) + data/nuts_correspondence
      |
      v
   clean                 reshape to long tables
      |
      v
   map to 240 units      keys; merged units; Greek 2011 population fill
      |
      v
   master table          population, GDP, logs, employment 2019/2020/2022, shock, recovery, net, flags
      |
      v
   [programming-capacity columns: z_so, z_github, group_so, so_active_2019, github_contributors, missing_reason]
      |                  not yet added by the script
      v
   statistics            notebooks/02_stats_analysis.ipynb
```

## Original and reconstructed code

| Part | Status |
|---|---|
| Download and reshaping of the Eurostat data; download of the NUTS workbooks | **Original** |
| NUTS keys, mapping to the 240 units, Greek 2011 population fill, master table | **Reconstructed** from documented rules, because no original code was found |

Verification: the script's output was compared cell by cell with the earlier files. Keys, employment, population and GDP match exactly; the master table differs in 4 cells (below). Some text and layout in the reconstruction were taken from the earlier files, so this is not an independent check. Details: `docs/group_question/01_classification_report.md` and `docs/group_question/01_short_report.md`.

## Known issues

1. **4 GDP cells.** In the earlier master table, GDP per inhabitant of `NL31+NL33` (41786 vs 41786.4), `PT16+PT18` (21293 vs 21293.9) and `PT17` (32074 vs 32074.7) has its decimals cut off, as in the programming-capacity file; `ln_gdp` of `PT16+PT18` differs as a result (9.9661 vs 9.9662).
2. **No Eurostat flags** in the population and GDP raw files.
3. **Revisions.** A new download from Eurostat changes 6 master-table cells (and some population and employment cells). Use the stored raw files.
4. **The programming-capacity section is not added yet.** The script builds the master table without those six columns (it has an empty placeholder for them).
5. **Notebook fingerprint unchanged.** The fixed-decisions cell is byte-for-byte as recorded in `STATISTICS_LOG.md` (SHA-256 `f01c950762a55edb45e86b088972c8194ed4ecc455b1cba96105efc96b86c434`). To keep it that way, a small setup cell before it moves to `data/processed/`; the comment inside the fixed cell ("the file sits next to this notebook") is therefore dated. The saved output of that cell was shortened to remove a local folder path. When you run it, it prints your own full folder path: clear outputs before committing.
6. **Older names in the documents.** The logs and check reports use the earlier folder names (for example `data/data_processed/stats_analysis.ipynb`), mention a group guide that is not in this repository, and `check_report_group_data.md` and the Task 3 summary also cover data the group question does not use (see the note at the top of each).
7. The region list and the Task 1 workbook still say the Greek 2011 fill is "Not yet applied"; it is applied.
8. The script that built the programming-activity counts, and its README, are listed as still missing in the statistics log.

Data sources: Eurostat (regional statistics and NUTS correspondence tables). The programming-capacity file is based on Stack Overflow and GitHub data.
