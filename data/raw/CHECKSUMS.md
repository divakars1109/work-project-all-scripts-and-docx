# Raw data files

Source: Eurostat. These are the stored copies the results were produced from.

| File | Content | Size (bytes) | SHA-256 | Source URL | Download date |
|---|---|---|---|---|---|
| `lfst_r_lfe2emprt_sdmx.csv` | Employment rates | 33,904,116 | `cdb9432350bb96c01efe2c85363847db0c0ac3f81b2affbab17ecc5ce2cdd068` | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/lfst_r_lfe2emprt?format=SDMX-CSV | 6 Oct 2026 17:19 +01:00 (`docs/group_question/download_log_3.md`) |
| `demo_r_pjangroup.csv` | Population on 1 January | 529,677 | `60be355f5b9d8b14a3d308d2241d0f22638c36c0a9bf4a72f4bf032c254dd02e` | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/demo_r_pjangroup?format=JSON&lang=EN&sex=T&age=TOTAL | no download log; file last modified 28 Sep 2026 17:26 (local time) |
| `nama_10r_2gdp.csv` | Regional GDP | 2,568,701 | `306d7026077bae51eec6271e44444ee3f842a7cfc22d1414b1743bdf7ddea5ae` | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nama_10r_2gdp?format=JSON&lang=EN | no download log; file last modified 28 Sep 2026 17:25 (local time) |

- `lfst_r_lfe2emprt_sdmx.csv` is Eurostat's answer as delivered.
- The population and GDP files are long tables converted from Eurostat's JSON answer, so their bytes are not Eurostat's own file. The URL is the address the download code builds. This route delivers no Eurostat flags.
- Eurostat revises data: a new download will not have the same checksum.

## NUTS correspondence workbooks (`data/nuts_correspondence/`)

| File | Size (bytes) | SHA-256 | Source URL | Download date |
|---|---|---|---|---|
| `NUTS2016-NUTS2021.xlsx` | 766,405 | `b17dcc379bb3586550ec3b16f3f474dd2a8a55b4cfdcdc1e1575097f1c2d4761` | https://ec.europa.eu/eurostat/documents/345175/629341/NUTS2021.xlsx | no download log; file last modified 28 Sep 2026 17:36 (local time) |
| `NUTS2021-NUTS2024.xlsx` | 392,401 | `46ff2dc0d2773807296ef22b57c1e55bbdbd427025dcb445057863f8fb6da0b2` | https://ec.europa.eu/eurostat/documents/345175/629341/NUTS2021-NUTS2024.xlsx | no download log; file last modified 28 Sep 2026 17:36 (local time) |

The 2021-2024 workbook now offered at that address differs from the stored one; the crosswalk built from either is identical.

Check a file: `sha256sum <file>` (Git Bash, Linux, macOS) or `Get-FileHash <file>` (PowerShell).
