# FluNet Preprocessing

[![Build & Test](https://img.shields.io/github/actions/workflow/status/sergezaugg/10_flunet_preprocessing/build_and_tests.yml?label=Build%20%26%20Test)](https://github.com/sergezaugg/10_flunet_preprocessing/actions/workflows/build_and_tests.yml)
[![Release-WHL](https://img.shields.io/github/actions/workflow/status/sergezaugg/10_flunet_preprocessing/build-py-pkg.yml?label=Release-WHL)](https://github.com/sergezaugg/10_flunet_preprocessing/actions/workflows/build-py-pkg.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
[![GitHub tag](https://img.shields.io/github/v/tag/sergezaugg/10_flunet_preprocessing)](https://github.com/sergezaugg/10_flunet_preprocessing/tags)
![License](https://img.shields.io/badge/license-MIT-green)

## Features
- Python package for downloading, cleaning and preprocessing WHO FluNet influenza data
- Has a few reusable preprocessing functions
- Return fixed pre-analysed items to be used in visualization apps

## Dev
```bash
pip install -e .
pip install pytest
python -m pytest tests/test_full.py -v
```

## Build wheel
```bash
pip install build
python -m build
```

## Install wheel
```bash
pip install https://github.com/sergezaugg/10_flunet_preprocessing/releases/download/v1.X.X/flunet_preproc-1.X.X-py3-none-any.whl
pip install dist/flunet_preproc-1.X.X-py3-none-any.whl    

```

## Usage

See the  [minimal usage script](tests/readme_usage.py)

## Dependencies
- Python 3.12
- pandas
- numpy
- requests

## Data source

[WHO FluNet](https://www.who.int/tools/flunet)

## License
[MIT © 2026 Serge Zaugg](LICENSE)


