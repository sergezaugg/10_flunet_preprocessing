# --------------------
# Author : Serge Zaugg
# Description : misc stuff
#  run locally : streamlit run stmain.py
# --------------------


# ---------------------------
# install local code in dev mode

# pip install pytest

# pip install -e .

# pip uninstall flunet_preproc

# ---------------------------
# run test in dev mode

# pytest tests/test_full.py -v
# python -m pytest tests/test_full.py -v





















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
