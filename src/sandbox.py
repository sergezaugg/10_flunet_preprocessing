# --------------------
# Author : Serge Zaugg
# Description : misc stuff
#  run locally : streamlit run stmain.py
# --------------------


# ---------------------------
# install local code in dev mode
# pip install -e .
# pip uninstall flunet_preproc


# ---------------------------
# Build package
# pip install build
# python -m build

# pip install https://github.com/sergezaugg/10_flunet_preprocessing/releases/download/v1.0.0/flunet_preproc-1.0.0-py3-none-any.whl
# pip install https://github.com/sergezaugg/10_flunet_preprocessing/releases/download/v1.0.0/flunet_preproc-1.0.0-py3-none-any.whl
# pip install https://github.com/sergezaugg/10_flunet_preprocessing/releases/download/v1.0.7.2/flunet_preproc-1.0.7.2-py3-none-any.whl
# pip install dist/flunet_preproc-1.0.7-py3-none-any.whl
# pip install --upgrade dist/flunet_preproc-1.0.8-py3-none-any.whl


# ---------------------------
# run test in dev mode
# pip uninstall flunet_preproc
# pip install pytest
# pip install -e .
# pytest tests/test_full.py -v











# ---------------------------
# install from github source code 

# pip install --upgrade git+https://github.com/sergezaugg/10_flunet_preprocessing.git@main
# flunet_preproc @ git+https://github.com/sergezaugg/10_flunet_preprocessing.git@ae3c91edd98de048ac6a64c754d213408099bae2
# flunet_preproc @ git+https://github.com/sergezaugg/10_flunet_preprocessing.git@v1.0.3
# flunet_preproc @ git+https://github.com/sergezaugg/10_flunet_preprocessing.git@v1.0.5














# ---------------------------
# pip install ruff

# my routine
# ruff check . --select I --fix  # Import sorting
# ruff check . --select F --fix  # Unused imports, undefined variables
# ruff format .


# just re-format
# ruff format --check .
# ruff format --check app.py
# ruff format my_script.py

# chek and fix all problems
# ruff check .
# ruff check . --fix

# check imports
# ruff check app.py --select I
# ruff check app.py --select I --fix
# ruff check . --select I --fix
#
# ruff rule SIM118


# ------------------------------------
# detect unused functions, attributes etc.
# pip install vulture
# vulture .
