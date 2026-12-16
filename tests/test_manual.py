# --------------------
# Author : Serge Zaugg
# Description : flunet preprocessing
# pip install -e .
# --------------------

from flunet_preproc import download_flunet_data, prepare_flunet_data

FLUNET_DATA_URL = "https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv"
# FLUNET_DATA_URL = "https://xmart-api-public.who.int/blablabal=csv" # intentional wrong path for dev

PARAM_LI_1 = {
    # (1) advanced pre-processing (slope / percent change)
    "time_range_trace_ma": 20,  # 15
    "time_range_stats_ma": 6,  # 6,
    "ma_n_min": 3,  # 3, # min n to compute slope
    # (2) advanced pre-processing (burden / above Baseline)
    "time_range_basli_bl": 52 * 4,
    "time_range_trace_bl": 20,
    "time_range_stats_bl": 6,  # 6,
    "bl_n_min": 3,  # 3, # min n to compute burden
    "quantile_val": 0.50,  # 0.65 # originally 0.65
    "mad_factor": 0.5,
    "tol_thld": 10,  # 10
    "na_thld": 0.40,  # tolerance for prop NAs
}

# make a second parameters version
PARAM_LI_2 = PARAM_LI_1.copy()
PARAM_LI_2["time_range_stats_ma"] = 9
PARAM_LI_2["ma_n_min"] = 5
PARAM_LI_2["time_range_stats_bl"] = 9
PARAM_LI_2["bl_n_min"] = 5

PARAM_LI_3 = PARAM_LI_1.copy()
PARAM_LI_3["time_range_stats_ma"] = 5
PARAM_LI_3["ma_n_min"] = 2
PARAM_LI_3["time_range_stats_bl"] = 5
PARAM_LI_3["bl_n_min"] = 2

# download and pre-process
df_dat, ts_download, sha256_download, dl_status = download_flunet_data(
    FLUNET_DATA_URL=FLUNET_DATA_URL
)


# apply main wrapper function
output_li_1 = prepare_flunet_data(
    df_dat, PARAM_LI_1, ts_download, sha256_download, dl_status
)
output_li_2 = prepare_flunet_data(
    df_dat, PARAM_LI_2, ts_download, sha256_download, dl_status
)
output_li_3 = prepare_flunet_data(
    df_dat, PARAM_LI_3, ts_download, sha256_download, dl_status
)


output_li_1["df_metri_bl"]["COUNTRY"].unique().shape
output_li_2["df_metri_bl"]["COUNTRY"].unique().shape
output_li_3["df_metri_bl"]["COUNTRY"].unique().shape


output_li_1["df_metri_ma"]["COUNTRY"].unique().shape
output_li_2["df_metri_ma"]["COUNTRY"].unique().shape
output_li_3["df_metri_ma"]["COUNTRY"].unique().shape


# output objects
len(output_li_1.keys())

output_li_1["ts_download"]
output_li_1["sha256_download"]
output_li_1["dl_status"]
# selected subset of columns, apply sanity checks and a few new derived variables
output_li_1["df_data"].shape
# only recent values - to make mini-trace plots slope
# contains the smoothed traces
output_li_1["df_trace_ma"].shape
output_li_1["trace_x_range_ma"]
output_li_1["stats_x_range_ma"]
# only recent values - to make mini-trace plots burden
# just a subset of df_data
output_li_1["df_trace_bl"].shape
output_li_1["trace_x_range_bl"]
output_li_1["stats_x_range_bl"]
# slope and burden for metrics cards
# only rows with an actual metric values are here
output_li_1["df_metri_bl"].shape
output_li_1["df_metri_ma"].shape
