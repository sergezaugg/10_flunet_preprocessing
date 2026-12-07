#--------------------             
# Author : Serge Zaugg
# Description: Full FluNet integration test
#
# pip install pytest
# pip install -e .
# pytest tests/test_full.py -v
#--------------------

import pandas as pd
import pytest
from flunet_preproc import download_flunet_data, prepare_flunet_data

# --------------------------------------------------
#  prep items for tests

FLUNET_DATA_URL = "https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv"

PARAM_LI = {
    # (1) advanced pre-processing (slope / percent change)
    "time_range_trace_ma": 20,
    "time_range_stats_ma": 6,
    "ma_n_min" : 3, # min n to compute slope 
    "ma_bin_size": 3,
    "ma_degree": 1,
    # (2) advanced pre-processing (burden / above Baseline)
    "time_range_basli_bl": 52 * 4,
    "time_range_trace_bl": 20,
    "time_range_stats_bl": 6,
    "bl_n_min" : 3, # min n to compute burden 
    "quantile_val": 0.50,
    "mad_factor": 0.5,
    "tol_thld": 10,
    "na_thld": 0.40,
}

@pytest.fixture(scope="session")
def downloaded_data():
    return download_flunet_data(FLUNET_DATA_URL=FLUNET_DATA_URL)

@pytest.fixture(scope="session")
def processed_data(downloaded_data):
    df_dat, ts_download, sha256_download, dl_status = downloaded_data
    return prepare_flunet_data(
        df_dat,
        par=PARAM_LI,
        ts_today=ts_download,
    )


# --------------------------------------------------
#  tests

def test_package_import():
    assert callable(download_flunet_data)
    assert callable(prepare_flunet_data)


def test_download(downloaded_data):
    df_dat, ts_download, sha256_download, dl_status = downloaded_data
    assert isinstance(df_dat, pd.DataFrame)
    assert not df_dat.empty
    assert df_dat.shape[1] == 53
    assert ts_download is not None
    assert isinstance(sha256_download, str)
    assert isinstance(dl_status, str)
    assert len(dl_status) > 0


def test_preprocessing_output_keys(processed_data):
    expected_keys = {
        "df_data",
        "df_latest_data",
        "df_trace_ma",
        "trace_x_range_ma",
        "stats_x_range_ma",
        "df_trace_bl",
        "trace_x_range_bl",
        "stats_x_range_bl",
        "df_metri_merged",
    }
    assert expected_keys.issubset(processed_data.keys())


def test_preprocessing_returns_dataframes(processed_data):
    dataframe_keys = [
        "df_data",
        "df_latest_data",
        "df_trace_ma",
        "df_trace_bl",
        "df_metri_merged",
    ]

    for key in dataframe_keys:
        assert isinstance(processed_data[key], pd.DataFrame), key
        assert not processed_data[key].empty, key


def test_preprocessing_output_columns(processed_data):
    assert {"COUNTRY", "INF_ALL"}.issubset(processed_data["df_data"].columns)
    assert "days_since" in processed_data["df_latest_data"].columns
    assert {"INF_MA"}.issubset(processed_data["df_trace_ma"].columns)
    assert {
        "INF_ALL_BASELINE",
        "REL_BURDEN",
        "PERC_CHANGE",
        "SLOPE",
    }.issubset(processed_data["df_metri_merged"].columns)






