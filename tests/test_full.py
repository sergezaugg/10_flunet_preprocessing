# --------------------
# Author : Serge Zaugg
# Description: Full FluNet integration test
# pip install -e .
# --------------------

import datetime

import pandas as pd
import pytest

from flunet_preproc import download_flunet_data, prepare_flunet_data

# --------------------------------------------------
#  prep items for tests

FLUNET_DATA_URL = "https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv"
# FLUNET_DATA_URL = "https://xmart-api-public.who.int/blablabal=csv" # intentional wrong path for dev

PARAM_LI_1 = {
    # (1) advanced pre-processing (slope / percent change)
    "time_range_trace_ma": 20,
    "time_range_stats_ma": 6,
    "ma_n_min": 3,  # min n to compute slope
    # (2) advanced pre-processing (burden / above Baseline)
    "time_range_basli_bl": 52 * 4,
    "time_range_trace_bl": 20,
    "time_range_stats_bl": 6,
    "bl_n_min": 3,  # min n to compute burden
    "quantile_val": 0.50,
    "mad_factor": 0.5,
    "tol_thld": 10,
    "na_thld": 0.40,
}

# make a second parameters version
PARAM_LI_2 = PARAM_LI_1.copy()
PARAM_LI_2["time_range_stats_ma"] = 9
PARAM_LI_2["ma_n_min"] = 5
PARAM_LI_2["time_range_stats_bl"] = 9
PARAM_LI_2["bl_n_min"] = 5

# make turd parameters version
PARAM_LI_3 = PARAM_LI_1.copy()
PARAM_LI_3["time_range_stats_ma"] = 5
PARAM_LI_3["ma_n_min"] = 2
PARAM_LI_3["time_range_stats_bl"] = 5
PARAM_LI_3["bl_n_min"] = 2


@pytest.fixture(scope="session")
def downloaded_data():
    return download_flunet_data(FLUNET_DATA_URL=FLUNET_DATA_URL)


# apply to several parameter sets
@pytest.fixture(
    scope="session",
    params=[
        PARAM_LI_1,
        PARAM_LI_2,
        PARAM_LI_3,
    ],
)
def processed_data(request, downloaded_data):
    df_dat, ts_download, sha256_download, dl_status = downloaded_data
    return prepare_flunet_data(
        df_dat, request.param, ts_download, sha256_download, dl_status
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
    assert isinstance(ts_download, datetime.datetime)
    assert isinstance(sha256_download, str)
    assert len(sha256_download) == 64
    assert isinstance(dl_status, str)
    assert len(dl_status) > 0


def test_preprocessing_output_keys(processed_data):
    expected_keys = {
        "ts_download",
        "sha256_download",
        "dl_status",
        "df_data",
        "df_trace_ma",
        "trace_x_range_ma",
        "stats_x_range_ma",
        "df_trace_bl",
        "trace_x_range_bl",
        "stats_x_range_bl",
        "df_metri_ma",
        "df_metri_bl",
    }
    assert expected_keys.issubset(processed_data.keys())


def test_preprocessing_returns_dataframes(processed_data):
    dataframe_keys = [
        "df_data",
        "df_trace_ma",
        "df_trace_bl",
        "df_metri_ma",
        "df_metri_bl",
    ]

    for key in dataframe_keys:
        assert isinstance(processed_data[key], pd.DataFrame), key
        assert not processed_data[key].empty, key


def test_preprocessing_output_columns(processed_data):
    assert {"COUNTRY", "INF_ALL"}.issubset(processed_data["df_data"].columns)
    assert {
        "COUNTRY",
        "CNTRY",
        "ORIGIN_SOURCE",
        "ISO_WEEKSTARTDATE",
        "INF_A",
        "INF_B",
        "INF_ALL",
    }.issubset(processed_data["df_trace_bl"].columns)
    assert {
        "COUNTRY",
        "CNTRY",
        "ORIGIN_SOURCE",
        "ISO_WEEKSTARTDATE",
        "INF_ALL",
    }.issubset(processed_data["df_trace_ma"].columns)


def test_preprocessing_metrics_columns(processed_data):
    assert {"INF_ALL_BASELINE", "REL_BURDEN", "rel_burden_is_max"}.issubset(
        processed_data["df_metri_bl"].columns
    )
    assert {"INF_ALL_BASELINE", "PERC_CHANGE", "perc_change_is_max"}.issubset(
        processed_data["df_metri_ma"].columns
    )
