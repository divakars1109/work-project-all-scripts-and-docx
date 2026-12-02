#!/usr/bin/env python3
"""Data preparation for the group question:
"Did EU NUTS 2 regions with excess programming capacity cope better with COVID-19?"

PURPOSE
    Prepare the data up to the point where the statistics start (the notebook
    stats_analysis.ipynb begins by loading the master table).

WHERE THE CODE COMES FROM (see 01_classification_report.md)
    The download and reshaping steps are original code (marked ORIGINAL). The
    mapping to the 240 units, the region keys and the master table had no saved
    code, so they were written again. Every function written again carries the
    comment
        RECONSTRUCTED from documented rules, not the original code
    Documented rules: the group guide (version 3), the Task 1 and Task 3 one-page
    summaries and the download logs. The checking scripts of the project served
    as a reference for rules and file layouts.

INPUTS (relative to the folder that holds this script; downloaded only if missing)
    Data_for_new_question/data/data_raw/originals/lfst_r_lfe2emprt_sdmx.csv
        Eurostat employment rates
    Data_for_new_question/data/data_raw/demo_r_pjangroup.csv
        Eurostat population on 1 January
    Data_for_new_question/data/data_raw/nama_10r_2gdp.csv
        Eurostat regional GDP
    Data_for_new_question/data/nuts_correspondence/NUTS2016-NUTS2021.xlsx
    Data_for_new_question/data/nuts_correspondence/NUTS2021-NUTS2024.xlsx
        Eurostat tables of region codes in the different NUTS versions

OUTPUTS (all in 01_prepared_output/; existing project files are never written to)
    lfst_r_lfe2emprt.csv                         cleaned employment table
    keys/nuts2_2021_eu27_region_list.csv         242 regions, 240 analysis units
    keys/crosswalk_nuts2016_to_2021.csv
    keys/crosswalk_nuts2024_to_2021.csv
    employment_rate_y15_64_240_units.csv
    population_240_units.csv
    gdp_pps_per_inhabitant_240_units.csv
    master_table_v3_240_units_without_moughit.csv
        the master table without the columns that need the programming-capacity
        file (see the last section)

HOW TO RUN
    python 01_prepared_data.py
    Needs Python 3 with the packages pandas, numpy, openpyxl and requests.
"""
import math
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# ===== CONFIGURATION =====
# All locations are worked out from where this script sits, so the project folder
# can be copied to another computer without editing anything.
BASE = Path(__file__).resolve().parent
DATA = BASE / "Data_for_new_question" / "data"
RAW = DATA / "data_raw"
WORKBOOKS = DATA / "nuts_correspondence"
OUT = BASE / "01_prepared_output"
DOWNLOADS = OUT / "downloaded_raw"          # used only when an input is missing

EMP_FILE = RAW / "originals" / "lfst_r_lfe2emprt_sdmx.csv"
POP_FILE = RAW / "demo_r_pjangroup.csv"
GDP_FILE = RAW / "nama_10r_2gdp.csv"
BOOK_2016 = "NUTS2016-NUTS2021.xlsx"
BOOK_2024 = "NUTS2021-NUTS2024.xlsx"

EMP_URL = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
           "lfst_r_lfe2emprt?format=SDMX-CSV")
JSON_URL = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{ds}"
JSON_FILTERS = {"demo_r_pjangroup": {"sex": "T", "age": "TOTAL"}}
BOOK_URLS = {
    BOOK_2016: "https://ec.europa.eu/eurostat/documents/345175/629341/NUTS2021.xlsx",
    BOOK_2024: "https://ec.europa.eu/eurostat/documents/345175/629341/NUTS2021-NUTS2024.xlsx",
}

# The rules below (down to the hand-written text) come from the documented
# project decisions.
# --- Study decisions ---------------------------------------------------------
N_REGIONS = 242                     # EU27 NUTS 2 regions, NUTS 2021 version
N_UNITS = 240                       # analysis units (two pairs are merged)
OUTCOME_YEARS = (2019, 2020, 2022)  # 2021 is not used (break in the series)
BASE_YEAR = 2019                    # year of the population and GDP controls
POP_YEARS = range(2000, 2026)       # years kept in the population file
COVERAGE_YEARS = range(2010, 2020)  # years counted in the region list
EMP_SEX, EMP_AGE = "T", "Y15-64"
HAB, MIO = "PPS_EU27_2020_HAB", "MIO_PPS_EU27_2020"   # GDP per head, total GDP

# Two pairs of regions had their shared border moved, so only each pair together
# can be followed over time.
MERGED_UNITS = {"NL31": "NL31+NL33", "NL33": "NL31+NL33",
                "PT16": "PT16+PT18", "PT18": "PT16+PT18"}
# Units that the 2024 version of NUTS describes with other codes. Their parts
# add up exactly to the 2021 unit.
CODES_2024 = {"NL31+NL33": ("NL35", "NL36"),
              "PT16+PT18": ("PT19", "PT1C", "PT1D"),
              "PT17": ("PT1A", "PT1B")}
# Codes retired before the study years. Their values are never copied to the new
# regions; they only explain why a value is missing.
RETIRED_CODES = {"HR02": ["HR04"], "HR05": ["HR04"], "HR06": ["HR04"],
                 "HU11": ["HU10"], "HU12": ["HU10"],
                 "IE04": ["IE01", "IE02"], "IE05": ["IE01", "IE02"], "IE06": ["IE01", "IE02"],
                 "LT01": ["LT00"], "LT02": ["LT00"],
                 "SI03": ["SI01", "SI02"], "SI04": ["SI01", "SI02"]}
# Greek population for 2011 is published under the previous codes of the same
# nine regions. This is the only value that is filled in anywhere.
GREEK_OLD_CODES = {"EL51": "EL11", "EL52": "EL12", "EL53": "EL13", "EL54": "EL21",
                   "EL61": "EL14", "EL62": "EL22", "EL63": "EL23", "EL64": "EL24",
                   "EL65": "EL25"}
GREEK_FILL_YEAR = 2011

# --- Hand-written text in the key files --------------------------------------
# These names and remarks were typed by hand when the key files were made. They
# cannot be derived from the Eurostat sources, so they are copied here word for
# word from the existing key files. The list of countries is also the EU27.
COUNTRY_NAMES = {
    "AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia",
    "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain",
    "FI": "Finland", "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland",
    "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia", "MT": "Malta",
    "NL": "Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden",
    "SI": "Slovenia", "SK": "Slovakia"}
_NL_NOTE = "Boundary shift between NL31 and NL33. Only the pair NL31+NL33 can be rebuilt."
_PT_NOTE = "PT1D was cut from parts of PT16 and PT18. Only the pair PT16+PT18 can be rebuilt."
REGION_NOTES = {"NL31": _NL_NOTE, "NL33": _NL_NOTE, "PT16": _PT_NOTE, "PT18": _PT_NOTE,
                "PT17": "PT1A + PT1B = ex-PT17 (workbook). Sum MIO_PPS, divide by PT17 population."}
# The Greek remarks still say "Not yet applied" although the population step does
# apply the fill. The text is kept as in the existing key file.
POP_GAP_NOTES = {code: (f"2011 population is stored under old code {old} "
                        "(continuity with 2010 and 2012 checked). Not yet applied.")
                 for code, old in GREEK_OLD_CODES.items()}
POP_GAP_NOTES.update({code: "Pre-2013 population exists only for the union under old code "
                            "HR04 (2001-2016)." for code in ("HR02", "HR05", "HR06")})
NOTES_2016 = {c: f"Merged into analysis unit {u} (see Crosswalk_2024_to_2021)."
              for c, u in MERGED_UNITS.items()}
NOTES_2016["HR04"] = ("HR04 data cannot be allocated to HR02, HR05, HR06. "
                      "Usable only as the union of the three.")
RELATED_2021 = {"NL35": "NL31/NL33 (boundary shift)", "NL36": "NL31/NL33 (boundary shift)",
                "PT19": "PT16/PT18 (shifted)", "PT1A": "PT17 (part)", "PT1B": "PT17 (part)",
                "PT1C": "PT16/PT18 (shifted)", "PT1D": "PT16/PT18 (new, cut from both)"}
HOW_TO_USE_2024 = ("SUM levels (e.g. MIO_PPS) over all 2024 codes with this analysis_unit, "
                   "then recompute any per-capita ratio.")


def shown(path):
    """Write a location relative to the project folder, for readable messages."""
    return path.relative_to(BASE).as_posix()


def read_as_text(path):
    """Read a table with every cell kept as text.

    Why: region codes, flags and empty cells must arrive exactly as stored. An
    empty cell stays empty, so a missing value is never turned into a number.
    """
    return pd.read_csv(path, dtype=str, keep_default_na=False, na_filter=False,
                       encoding="utf-8-sig")


# ===== 1. IMPORT =====
def download_file(url, dest):
    """Save a large file exactly as delivered, retrying short failures.

    ORIGINAL logic from Data_for_new_question/scripts/download_eurostat.py.
    """
    session = requests.Session()
    retry = Retry(total=5, connect=5, read=5, status=5, backoff_factor=2,
                  status_forcelist=(429, 500, 502, 503, 504),
                  allowed_methods=("GET",))
    session.mount("https://", HTTPAdapter(max_retries=retry))
    session.headers["User-Agent"] = "eurostat-download-script/1.0"
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        with session.get(url, stream=True, timeout=(30, 600)) as response:
            response.raise_for_status()
            with open(dest, "wb") as handle:
                for chunk in response.iter_content(1 << 20):
                    handle.write(chunk)
    except requests.RequestException as error:
        dest.unlink(missing_ok=True)    # a half-written file must not be reused
        sys.exit(f"STOP: download failed for {url}: {error}")


def download_employment(dest):
    """Download the employment table and make sure it really is the table.

    Why: an error page can arrive instead of data.
    ORIGINAL logic from Data_for_new_question/scripts/download_eurostat.py.
    """
    download_file(EMP_URL, dest)
    with open(dest, "rb") as handle:
        start = handle.read(400)
    if not start.lstrip(b"\xef\xbb\xbf").startswith(b"DATAFLOW"):
        dest.unlink()
        sys.exit(f"STOP: Eurostat did not return the expected table: {start[:200]!r}")


def download_workbook(name, dest):
    """Download one region-code workbook from Eurostat.

    ORIGINAL CODE: download_nuts_crosswalk in build_thesis_dataset.py
    (28 September 2026).
    """
    r = requests.get(BOOK_URLS[name], timeout=120)
    r.raise_for_status()
    dest.parent.mkdir(parents=True, exist_ok=True)
    with open(dest, "wb") as f:
        f.write(r.content)


def parse_jsonstat(js):
    """Turn Eurostat's compact JSON answer into one row per value.

    Why: the answer lists values by position only; each position has to be
    translated back into region, year and so on. Positions without a value do
    not appear, and this route delivers no Eurostat flags.

    ORIGINAL CODE: check_nuts2_coverage_new.py (28 September 2026).
    """
    ids, sizes = js["id"], js["size"]
    cats = []
    for d in ids:
        idx = js["dimension"][d]["category"]["index"]
        if isinstance(idx, dict):                       # {code: position}
            cats.append([c for c, _ in sorted(idx.items(), key=lambda kv: kv[1])])
        else:                                           # [code, code, ...]
            cats.append(list(idx))
    rows = []
    for k, v in js["value"].items():
        k = int(k)
        pos = []
        for size in reversed(sizes):                    # unravel flat index (row-major)
            pos.append(k % size)
            k //= size
        pos.reverse()
        rows.append({d: cats[i][p] for i, (d, p) in enumerate(zip(ids, pos))} | {"value": v})
    return pd.DataFrame(rows)


def download_json_table(dataset, dest):
    """Download the population or GDP table and save it as a long table.

    Why: used only when the stored copy is missing. Population is limited to both
    sexes and all ages to keep the download small.

    ORIGINAL CODE: check_nuts2_coverage_new.py (28 September 2026).
    """
    url = JSON_URL.format(ds=dataset)
    params = {"format": "JSON", "lang": "EN"}
    flt = JSON_FILTERS.get(dataset, {})
    table = None
    if flt:
        try:
            r = requests.get(url, params={**params, **flt}, timeout=120)
            r.raise_for_status()
            table = parse_jsonstat(r.json())
        except Exception as error:
            print(f"{dataset}: filtered download failed ({error}); retrying unfiltered")
    if table is None:
        r = requests.get(url, params=params, timeout=300)
        r.raise_for_status()
        table = parse_jsonstat(r.json())
    dest.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(dest, index=False)


def existing_or_downloaded(stored, downloader):
    """Use the copy stored in the project; download only if there is none."""
    if stored.exists():
        return stored
    fallback = DOWNLOADS / stored.name
    if not fallback.exists():
        downloader(fallback)
    return fallback


def import_data():
    """Load every input.

    Why: using the stored files keeps the results tied to one fixed version of
    the Eurostat data. A new download can differ because Eurostat revises data.
    """
    employment = existing_or_downloaded(EMP_FILE, download_employment)
    population = existing_or_downloaded(
        POP_FILE, lambda dest: download_json_table("demo_r_pjangroup", dest))
    gdp = existing_or_downloaded(
        GDP_FILE, lambda dest: download_json_table("nama_10r_2gdp", dest))
    books = {name: existing_or_downloaded(
                 WORKBOOKS / name, lambda dest, n=name: download_workbook(n, dest))
             for name in (BOOK_2016, BOOK_2024)}
    return {
        "employment": read_as_text(employment),
        "population": read_as_text(population),
        "gdp": read_as_text(gdp),
        "books": books,
    }


# ===== 2. CLEAN =====
def clean_employment(raw):
    """Turn the employment download into a plain long table (one value per row).

    Why: the download carries bookkeeping columns and technical column names.
    No region, year, value or flag is filtered out or changed, and missing
    values stay empty.

    ORIGINAL logic from download_eurostat.py; leaving out the empty
    confidentiality column follows docs/download_log_3.md.
    """
    table = raw.drop(columns=[c for c in ("DATAFLOW", "LAST UPDATE") if c in raw.columns])
    table = table.rename(columns={"TIME_PERIOD": "time", "OBS_VALUE": "value",
                                  "OBS_FLAG": "flag"})
    table.columns = [c.lower() for c in table.columns]
    if "conf_status" in table.columns and (table["conf_status"] == "").all():
        table = table.drop(columns="conf_status")
    dimensions = [c for c in table.columns
                  if c not in ("time", "value", "flag", "conf_status")]
    order = dimensions + ["time", "value"]
    order += [c for c in ("flag", "conf_status") if c in table.columns]
    return table[order]


def clean_data(data):
    """Bring all inputs to the same shape.

    Why: only the employment file needs reshaping. The population and GDP files
    are already long tables, made that way when they were downloaded.
    """
    cleaned = dict(data)
    cleaned["employment"] = clean_employment(data["employment"])
    return cleaned


# ===== 3. MAP TO THE 240 ANALYSIS UNITS =====
# RECONSTRUCTED from documented rules, not the original code
def read_sheet(path, sheet):
    """Read one sheet of a region-code workbook as text, without stray spaces."""
    table = pd.read_excel(path, sheet_name=sheet, dtype=str, keep_default_na=False)
    table.columns = [str(c).split("\n")[0].strip() for c in table.columns]
    return table.apply(lambda column: column.str.strip())


# RECONSTRUCTED from documented rules, not the original code
def is_eu27_region(code):
    """A real EU27 NUTS 2 code. Codes ending in ZZ ("extra-regio") are not regions."""
    return len(code) == 4 and code[:2] in COUNTRY_NAMES and not code.endswith("ZZ")


# RECONSTRUCTED from documented rules, not the original code
def values_by_key(table):
    """Make a look-up (region, year) -> stored text, for non-empty values only."""
    return {(g, int(t)): v for g, t, v in zip(table["geo"], table["time"], table["value"])
            if v != ""}


# RECONSTRUCTED from documented rules, not the original code
def population_lookup(population):
    """Population on 1 January, both sexes, all ages."""
    rows = population[(population["sex"] == "T") & (population["age"] == "TOTAL")]
    return values_by_key(rows)


# RECONSTRUCTED from documented rules, not the original code
def build_region_list(book_2016, gdp, population):
    """List the 242 regions of the 2021 map and the analysis unit of each.

    Why: this list is the backbone of the study; every other table is brought
    onto its 240 analysis units. It also records, per region, which GDP codes to
    use and how many of the years 2010-2019 have data.
    """
    sheet = read_sheet(book_2016, "NUTS & SR 2021")
    level1 = sheet[sheet["NUTS level"] == "1"]
    nuts1_labels = dict(zip(level1["Code 2021"], level1["NUTS level 1"]))
    level2 = sheet[(sheet["NUTS level"] == "2") & sheet["Code 2021"].map(is_eu27_region)]

    hab = values_by_key(gdp[gdp["unit"] == HAB])
    pop = population_lookup(population)
    rows = []
    for code, label in sorted(zip(level2["Code 2021"], level2["NUTS level 2"])):
        unit = MERGED_UNITS.get(code, code)
        if unit in CODES_2024:
            gdp_codes = CODES_2024[unit]
            mapping = ("merged pair (exact at pair level)" if "+" in unit
                       else "rebuild from 2024 codes (exact sum)")
        else:
            gdp_codes, mapping = (code,), "direct"
        rows.append({
            "code_2021": code, "label_2021": label,
            "country_code": code[:2], "country": COUNTRY_NAMES[code[:2]],
            "nuts1_code": code[:3], "nuts1_label": nuts1_labels[code[:3]],
            "gdp_code_used": "+".join(gdp_codes), "gdp_mapping": mapping,
            "analysis_unit": unit,
            "gdp_years_2010_2019": str(sum(all((g, y) in hab for g in gdp_codes)
                                           for y in COVERAGE_YEARS)),
            "pop_years_2010_2019": str(sum((code, y) in pop for y in COVERAGE_YEARS)),
            "note": REGION_NOTES.get(code, ""),
            "pop_gap_fix": POP_GAP_NOTES.get(code, ""),
        })
    regions = pd.DataFrame(rows)
    if len(regions) != N_REGIONS or regions["analysis_unit"].nunique() != N_UNITS:
        sys.exit(f"STOP: expected {N_REGIONS} regions in {N_UNITS} units, found "
                 f"{len(regions)} in {regions['analysis_unit'].nunique()}.")
    return regions


# RECONSTRUCTED from documented rules, not the original code
def build_crosswalk_2016(book_2016):
    """Show how each 2016 region code relates to the 2021 map.

    Why: older data use 2016 codes. Only one region was truly redrawn (HR04, split
    into three regions that cannot be separated in old data); a few were renamed.
    """
    sheet = read_sheet(book_2016, "Changes detailed NUTS 2016-2021")
    level2 = sheet[(sheet["NUTS level"] == "2") & sheet["Code 2016"].map(is_eu27_region)]
    successors = sheet[(sheet["NUTS level"] == "2") & (sheet["Code 2016"] == "")]
    rows = []
    for old, new, label, comment in sorted(zip(level2["Code 2016"], level2["Code 2021"],
                                               level2["NUTS level 2"], level2["Change comments"])):
        if new == "":
            # No single successor: the workbook comment names the new regions.
            parts = [c for c in re.findall(r"\b[A-Z]{2}[A-Z0-9]{2}\b", comment)
                     if c in set(successors["Code 2021"])]
            code_2021, unit, relation = "+".join(sorted(parts)), "", "split, not separable"
        else:
            if new != old:
                sys.exit(f"STOP: unexpected recoding {old} -> {new} in the 2016 workbook.")
            code_2021, unit = new, MERGED_UNITS.get(new, new)
            relation = "renamed, same code" if "name change" in comment else "identical"
        rows.append({"code_2016": old, "label_2016": label, "code_2021": code_2021,
                     "analysis_unit": unit, "relation": relation,
                     "note": NOTES_2016.get(old, "")})
    return pd.DataFrame(rows)


# RECONSTRUCTED from documented rules, not the original code
def build_crosswalk_2024(book_2024):
    """Show how each 2024 region code relates to the 2021 analysis units.

    Why: recent Eurostat releases use 2024 codes for parts of the Netherlands and
    Portugal.
    """
    sheet = read_sheet(book_2024, "NUTS2024")
    level2 = sheet[(sheet["NUTS level"] == "2") & sheet["NUTS Code"].map(is_eu27_region)]
    unit_of = {code: unit for unit, codes in CODES_2024.items() for code in codes}
    rows = []
    for code, label in sorted(zip(level2["NUTS Code"], level2["NUTS label"])):
        changed = code in unit_of
        rows.append({"code_2024": code, "label_2024": label,
                     "related_code_2021": RELATED_2021[code] if changed else code,
                     "analysis_unit": unit_of.get(code, code),
                     "relation": "changed in 2024" if changed else "identical",
                     "how_to_use": HOW_TO_USE_2024 if changed else ""})
    return pd.DataFrame(rows)


# RECONSTRUCTED from documented rules, not the original code
def units_of(regions):
    """The analysis units in list order, each with its country and 2021 codes."""
    units = {}
    for code, unit, country in zip(regions["code_2021"], regions["analysis_unit"],
                                   regions["country_code"]):
        units.setdefault(unit, (country, []))[1].append(code)
    return units


# RECONSTRUCTED from documented rules, not the original code
def code_sets(unit, codes_2021):
    """The ways a unit can be put together: its 2021 codes first, then 2024 codes.

    Why: Eurostat switched code versions in different years in different tables.
    """
    options = [tuple(codes_2021)]
    if unit in CODES_2024:
        options.append(CODES_2024[unit])
    return options


# RECONSTRUCTED from documented rules, not the original code
def first_complete(options, year, lookup):
    """The first code set in which every member has a value for this year."""
    return next((codes for codes in options if all((c, year) in lookup for c in codes)), None)


# RECONSTRUCTED from documented rules, not the original code
def map_employment(employment, population, regions):
    """Employment rate (ages 15-64, both sexes) for every unit and year.

    Why: a merged unit gets the average of its members weighted by population
    (all ages, because the 15-64 population is not in the project, so this is an
    approximation). Flags of all members are kept. Missing values stay empty.
    """
    rows = employment[(employment["sex"] == EMP_SEX) & (employment["age"] == EMP_AGE)]
    rate = values_by_key(rows)
    flag = {(g, int(t)): f for g, t, f in zip(rows["geo"], rows["time"], rows["flag"])}
    pop = population_lookup(population)
    years = sorted({int(t) for t in employment["time"]})

    out = []
    for unit, (country, codes_2021) in units_of(regions).items():
        for year in years:
            row = {"analysis_unit": unit, "country_code": country, "year": str(year),
                   "employment_rate": "", "flag": "", "source_level": "NUTS2",
                   "merge_method": "", "members_used": ""}
            codes = first_complete(code_sets(unit, codes_2021), year, rate)
            if codes is None:
                had_old = any((c, year) in rate for c in RETIRED_CODES.get(unit, []))
                row["source_level"] = "old_code_missing" if had_old else "no_data"
            elif len(codes) == 1:
                row.update(employment_rate=rate[(codes[0], year)], flag=flag[(codes[0], year)],
                           merge_method="direct", members_used=codes[0])
            else:
                weights = [float(pop[(c, year)]) for c in codes]
                mean = (sum(float(rate[(c, year)]) * w for c, w in zip(codes, weights))
                        / sum(weights))
                row.update(employment_rate=str(round(mean, 4)),
                           flag="".join(sorted(set("".join(flag[(c, year)] for c in codes)))),
                           merge_method="population-weighted mean of members",
                           members_used="+".join(codes))
            out.append(row)
    return pd.DataFrame(out)


# RECONSTRUCTED from documented rules, not the original code
def map_population(population, regions):
    """Population on 1 January for every unit and year.

    Why: merged units are the sum of their members. The nine Greek values for
    2011 are taken from the previous region codes and marked in fill_flag.
    """
    pop = population_lookup(population)
    out = []
    for unit, (country, codes_2021) in units_of(regions).items():
        for year in POP_YEARS:
            row = {"analysis_unit": unit, "country_code": country, "year": str(year),
                   "population_1_jan": "", "members_used": "", "merge_method": "",
                   "fill_flag": ""}
            codes = first_complete(code_sets(unit, codes_2021), year, pop)
            old = GREEK_OLD_CODES.get(unit)
            if codes is not None:
                value = (pop[(codes[0], year)] if len(codes) == 1
                         else str(sum(float(pop[(c, year)]) for c in codes)))
                row.update(population_1_jan=value, members_used="+".join(codes),
                           merge_method="direct" if len(codes) == 1 else "sum of members")
            elif year == GREEK_FILL_YEAR and (old, year) in pop:
                row.update(population_1_jan=pop[(old, year)], members_used=old,
                           merge_method="direct (old code)", fill_flag="filled_from_old_code")
            out.append(row)
    return pd.DataFrame(out)


# RECONSTRUCTED from documented rules, not the original code
def map_gdp(gdp, regions):
    """GDP per inhabitant in purchasing power standards for every unit and year.

    Why: figures per head cannot be added up. For a unit built from several
    regions, total GDP is summed and divided by the number of inhabitants implied
    by each member (total GDP divided by GDP per head).
    """
    per_head = values_by_key(gdp[gdp["unit"] == HAB])
    total = values_by_key(gdp[gdp["unit"] == MIO])
    years = sorted({int(t) for t in gdp["time"]})
    gdp_codes = dict(zip(regions["analysis_unit"], regions["gdp_code_used"]))

    out = []
    for unit, (country, _) in units_of(regions).items():
        codes = gdp_codes[unit].split("+")
        for year in years:
            row = {"analysis_unit": unit, "country_code": country, "year": str(year),
                   "gdp_pps_per_inhabitant": "", "gdp_mio_pps": "",
                   "members_used": "", "merge_method": ""}
            has_total = all((c, year) in total for c in codes)
            has_per_head = all((c, year) in per_head for c in codes)
            if len(codes) == 1 and has_per_head:
                row.update(gdp_pps_per_inhabitant=per_head[(codes[0], year)],
                           gdp_mio_pps=total.get((codes[0], year), ""),
                           merge_method="direct (Eurostat PPS per inhabitant)")
            elif has_total and has_per_head:
                # fsum adds decimals without piling up rounding noise.
                level = math.fsum(float(total[(c, year)]) for c in codes)
                inhabitants = math.fsum(float(total[(c, year)]) * 1e6 / float(per_head[(c, year)])
                                        for c in codes)
                row.update(gdp_pps_per_inhabitant=str(round(level * 1e6 / inhabitants, 1)),
                           gdp_mio_pps=str(level),
                           merge_method="sum of MIO_PPS / sum of implied population of members")
            elif has_total:
                # Total GDP exists but Eurostat publishes no figure per head.
                level = (total[(codes[0], year)] if len(codes) == 1
                         else str(math.fsum(float(total[(c, year)]) for c in codes)))
                row.update(gdp_mio_pps=level, merge_method="level only (per-head missing in source)")
            if row["merge_method"]:
                row["members_used"] = "+".join(codes)
            out.append(row)
    return pd.DataFrame(out)


# RECONSTRUCTED from documented rules, not the original code
def map_to_units(cleaned):
    """Build the region keys, then bring all three data sets onto the 240 units.

    Why: Eurostat publishes some regions under older or newer codes; only after
    this step can the tables be joined.
    """
    books = cleaned["books"]
    regions = build_region_list(books[BOOK_2016], cleaned["gdp"], cleaned["population"])
    return {
        "regions": regions,
        "crosswalk_2016": build_crosswalk_2016(books[BOOK_2016]),
        "crosswalk_2024": build_crosswalk_2024(books[BOOK_2024]),
        "employment": map_employment(cleaned["employment"], cleaned["population"], regions),
        "population": map_population(cleaned["population"], regions),
        "gdp": map_gdp(cleaned["gdp"], regions),
    }


# ===== 4. BUILD THE MASTER TABLE =====
# RECONSTRUCTED from documented rules, not the original code
def whole_if_whole(text):
    """Write 27200.0 as 27200, but keep real decimals such as 41786.4."""
    if text == "":
        return ""
    number = float(text)
    return str(int(number)) if number.is_integer() else text


# RECONSTRUCTED from documented rules, not the original code
def log_4(text):
    """Natural logarithm, four decimals; empty stays empty."""
    return "" if text == "" else str(round(float(np.log(float(text))), 4))


# RECONSTRUCTED from documented rules, not the original code
def change(later, earlier):
    """Change in percentage points; empty if either year is missing."""
    if later == "" or earlier == "":
        return ""
    return str(round(float(later) - float(earlier), 4))


# RECONSTRUCTED from documented rules, not the original code
def build_master_table(mapped):
    """One row per analysis unit with everything the statistics need.

    Why: the statistics read a single table, so nothing can drift between steps.
    Controls are population and GDP per inhabitant of 2019 and their logs. The
    outcome years are 2019, 2020 and 2022; shock is 2019 to 2020, recovery is
    2020 to 2022 and net is 2019 to 2022. Nothing is filled in.
    """
    def of_year(table, year):
        return table[table["year"] == str(year)].set_index("analysis_unit")

    pop = of_year(mapped["population"], BASE_YEAR)["population_1_jan"]
    gdp = of_year(mapped["gdp"], BASE_YEAR)["gdp_pps_per_inhabitant"]
    emp = {y: of_year(mapped["employment"], y) for y in OUTCOME_YEARS}
    first, shock_year, last = OUTCOME_YEARS

    rows = []
    for unit, (country, _) in units_of(mapped["regions"]).items():
        rate = {y: emp[y].loc[unit, "employment_rate"] for y in OUTCOME_YEARS}
        row = {"analysis_unit": unit, "country_code": country,
               "population_2019": whole_if_whole(pop[unit]),
               "gdp_pps_per_inhabitant_2019": whole_if_whole(gdp[unit]),
               "ln_pop": log_4(pop[unit]), "ln_gdp": log_4(gdp[unit])}
        row.update({f"emp_{y}": rate[y] for y in OUTCOME_YEARS})
        row["shock"] = change(rate[shock_year], rate[first])
        row["recovery"] = change(rate[last], rate[shock_year])
        row["net"] = change(rate[last], rate[first])
        row.update({f"flag_emp_{y}": emp[y].loc[unit, "flag"] for y in OUTCOME_YEARS})
        rows.append(row)
    return pd.DataFrame(rows)


# ===== 5. SAVE =====
def save_outputs(cleaned, mapped, master):
    """Write every result into the new output folder.

    Why: the existing project files stay untouched, so both can be compared.
    """
    results = {
        "lfst_r_lfe2emprt.csv": cleaned["employment"],
        "keys/nuts2_2021_eu27_region_list.csv": mapped["regions"],
        "keys/crosswalk_nuts2016_to_2021.csv": mapped["crosswalk_2016"],
        "keys/crosswalk_nuts2024_to_2021.csv": mapped["crosswalk_2024"],
        "employment_rate_y15_64_240_units.csv": mapped["employment"],
        "population_240_units.csv": mapped["population"],
        "gdp_pps_per_inhabitant_240_units.csv": mapped["gdp"],
        "master_table_v3_240_units_without_moughit.csv": master,
    }
    for name, table in results.items():
        path = OUT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        table.to_csv(path, index=False, encoding="utf-8", lineterminator="\n")
        print(f"Saved {shown(path)} ({len(table):,} rows, {table.shape[1]} columns)")


def main():
    cleaned = clean_data(import_data())
    mapped = map_to_units(cleaned)
    master = build_master_table(mapped)
    save_outputs(cleaned, mapped, master)
    print("The master table does not yet include the programming-capacity columns.")


# ===== MOUGHIT'S DATA (to be added) =====
def add_programming_capacity(master):
    """PLACEHOLDER for Moughit. Not called yet.

    Input to add:  programming_capacity_2019_240_units.csv
    Master table columns that wait for it:
        z_so, z_github, group_so, so_active_2019, github_contributors, missing_reason
    To check with him: in the existing master table, GDP per inhabitant of the
    three rebuilt units is cut to a whole number, as in his file, and differs
    from the GDP file used here.
    """
    raise NotImplementedError("Moughit's programming-capacity data has not been added yet.")


if __name__ == "__main__":
    main()
