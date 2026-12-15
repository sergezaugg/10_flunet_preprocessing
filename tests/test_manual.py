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
    "ma_bin_size": 3,  # bin size of smoother
    "ma_degree": 1,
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
output_li_1 = prepare_flunet_data(df_dat, PARAM_LI_1, ts_download, sha256_download , dl_status)
output_li_2 = prepare_flunet_data(df_dat, PARAM_LI_2, ts_download, sha256_download , dl_status)
output_li_3 = prepare_flunet_data(df_dat, PARAM_LI_3, ts_download, sha256_download , dl_status)


output_li_1["df_metri_bl"]['COUNTRY'].unique().shape
output_li_2["df_metri_bl"]['COUNTRY'].unique().shape
output_li_3["df_metri_bl"]['COUNTRY'].unique().shape


output_li_1["df_metri_ma"]['COUNTRY'].unique().shape
output_li_2["df_metri_ma"]['COUNTRY'].unique().shape
output_li_3["df_metri_ma"]['COUNTRY'].unique().shape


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













# # -------------------------
# # do step by steps 

# par = PARAM_LI_1
# ts_today=ts_download

# # direct import because not exposed in package 
# from src.flunet_preproc.flunet_preproc import (
#     preprocess_flunet_data,
#     compute_recent_slope,
#     compute_recent_level,
#     compute_percent_change,
#     )

# # selected subset of columns, apply sanity checks and a few new derived variables
# df_data = preprocess_flunet_data(df=df_dat)

# print(df_data.shape)

# # (1) advanced pre-processing: compute slope 
# obj = compute_recent_slope(
#     df_data=df_data,
#     # time frames
#     ref_date=ts_today,
#     time_range_trace=par["time_range_trace_ma"],
#     time_range_stats=par["time_range_stats_ma"],
#     # smoother
#     ma_bin_size=par["ma_bin_size"],
#     ma_degree=par["ma_degree"],
#     n_min=par["ma_n_min"],
# )

# df_trace_ma, trace_x_range_ma, dfma_temp, stats_x_range_ma = obj  # unwrap

# # (2) advanced pre-processing (Flu Burden above Baseline)
# obj = compute_recent_level(
#     df_data=df_data,
#     # time frames
#     ref_date=ts_today,
#     time_range_basli=par["time_range_basli_bl"],
#     time_range_trace=par["time_range_trace_bl"],
#     time_range_stats=par["time_range_stats_bl"],
#     # params for baseline thdl
#     quantile_val=par["quantile_val"],
#     tol_thld=par["tol_thld"],
#     na_thld=par["na_thld"],
#     mad_factor=par["mad_factor"],
#     n_min=par["bl_n_min"],
# )

# df_trace_bl, trace_x_range_bl, dfbl_temp, stats_x_range_bl = obj  # unwrap


# dfma_temp = dfma_temp.dropna(subset=["SLOPE"])
# dfbl_temp = dfbl_temp.dropna(subset=["REL_BURDEN"])

# dfma_temp['COUNTRY'].unique().shape
# dfbl_temp['COUNTRY'].unique().shape

# # (3) combine bl and slope to compute PERC_CHANGE
# dfma_temp = compute_percent_change(dfma_temp, dfbl_temp)

# dfma_temp['COUNTRY'].unique().shape
# dfbl_temp['COUNTRY'].unique().shape

# # (4) derive new indicator columns for 'COMBINED' = 'MAXCOMBINE'
# dfbl_temp["rel_burden_is_max"] = dfbl_temp["REL_BURDEN"].eq(
#     dfbl_temp.groupby("COUNTRY")["REL_BURDEN"].transform("max")
# )
# dfma_temp["perc_change_is_max"] = dfma_temp["PERC_CHANGE"].eq(
#     dfma_temp.groupby("COUNTRY")["PERC_CHANGE"].transform("max")
# )


