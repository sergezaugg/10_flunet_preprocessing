# FluNet Preprocessing

[![Build&Test](https://github.com/sergezaugg/10_flunet_preprocessing/actions/workflows/build_and_tests.yml/badge.svg)](https://github.com/sergezaugg/10_flunet_preprocessing/actions/workflows/build_and_tests.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
[![GitHub tag](https://img.shields.io/github/v/tag/sergezaugg/10_flunet_preprocessing)](https://github.com/sergezaugg/10_flunet_preprocessing/tags)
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

Requires Python 3.12

Install directly from GitHub:

```bash
pip install git+https://github.com/sergezaugg/10_flunet_preprocessing.git@main
pip install git+https://github.com/sergezaugg/10_flunet_preprocessing.git@vX.X.X
```

## Usage

See the  [minimal usage script](tests/readme_usage.py)

## Dependencies

- pandas
- numpy
- requests

## Data source

[WHO FluNet](https://www.who.int/tools/flunet)

## License
[MIT © 2026 Serge Zaugg](LICENSE)


