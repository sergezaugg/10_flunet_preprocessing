# FluNet Preprocessing

[![Python package tests](https://github.com/sergezaugg/10_flunet_preprocessing/actions/workflows/tests.yml/badge.svg)](https://github.com/sergezaugg/10_flunet_preprocessing/actions/workflows/tests.yml)

![Python](https://img.shields.io/badge/python-3.12%2B-blue)

![License](https://img.shields.io/badge/license-MIT-green)

A lightweight Python package for downloading and preprocessing WHO FluNet influenza surveillance data.

Designed to share reusable preprocessing functions across data analysis and visualization applications.

## Features

- Download WHO FluNet data via API
- Data cleaning and preprocessing
- Moving averages and baseline calculations
- Trend and surveillance metrics
- Reusable outputs for downstream analysis

## Installation

Requires Python ≥ 3.12.

Install directly from GitHub:

```bash
pip install git+https://github.com/sergezaugg/10_flunet_preprocessing.git
```

Or install locally in editable mode:

```bash
pip install -e .
```

## Usage

```python
from flunet_preproc import download_flunet_data, prepare_flunet_data

FLUNET_DATA_URL = "https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv"

param_li = {
    "max_countries_in_plots" : 20,
    "nw_global" : 6, 
    "top_n" : 5, # how much to show in 'top' pages
    # (1) advanced pre-processing (slope / percent change)
    "nw_ma" : 20, 
    "ma_bin_size" : 3, 
    "ma_degree" : 1,
    "nw_slo" : 6, 
    # (2) advanced pre-processing (burden / above Baseline)
    "time_range_basli" : 52*4,
    "quantile_val" : 0.50, 
    "mad_factor" : 0.5,
    "tol_thld" : 10, 
    "na_thld" : 0.40, # tolerance for prop NAs 
    "time_range_trace" : 24,
    "time_range_stats" : 6
}

df_dat, ts_download, sha256_download, dl_status = download_flunet_data(FLUNET_DATA_URL = FLUNET_DATA_URL)

output_li = prepare_flunet_data(df_dat, par = param_li, ts_today = ts_download)

output_li.keys()

```

`output_li` contains processed DataFrames and derived surveillance metrics.

## Testing

Run the integration tests with pytest:

```bash
pip install -e .
pip install pytest
pytest tests/ -v
```

Tests cover data downloading, preprocessing and output validation.

## Dependencies

- pandas
- numpy
- requests

## Data source

[WHO FluNet](https://www.who.int/tools/flunet)

## License
[MIT © 2026 Serge Zaugg](LICENSE)


