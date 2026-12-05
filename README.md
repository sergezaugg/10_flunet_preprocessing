# FluNet Preprocessing

[![Python package tests](https://github.com/sergezaugg/10_flunet_preprocessing/actions/workflows/tests.yml/badge.svg)](https://github.com/sergezaugg/10_flunet_preprocessing/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
![License](https://img.shields.io/badge/license-MIT-green)
[![GitHub tag](https://img.shields.io/github/v/tag/USERNAME/REPOSITORY)](https://github.com/USERNAME/REPOSITORY/tags)
[![Version](https://img.shields.io/github/v/tag/USERNAME/REPOSITORY)](https://github.com/USERNAME/REPOSITORY/tags)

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

# TBD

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


