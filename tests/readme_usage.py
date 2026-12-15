# --------------------
# Description : flunet preprocessing minimal example 
# --------------------

from flunet_preproc import download_flunet_data, prepare_flunet_data

FLUNET_DATA_URL = "https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv"

PARAM_LI_1 = {
    # (1) pre-processing (slope / percent change)
    "time_range_trace_ma": 20,  # 15
    "time_range_stats_ma": 6,  # 6,
    "ma_n_min": 3,  # 3, # min n to compute slope
    "ma_bin_size": 3,  # bin size of smoother
    "ma_degree": 1,
    # (2) pre-processing (burden / above Baseline)
    "time_range_basli_bl": 52 * 4,
    "time_range_trace_bl": 20,
    "time_range_stats_bl": 6,  # 6,
    "bl_n_min": 3,  # 3, # min n to compute burden
    "quantile_val": 0.50,  # 0.65 # originally 0.65
    "mad_factor": 0.5,
    "tol_thld": 10,  # 10
    "na_thld": 0.40,  # tolerance for prop NAs
}

# download and 
df_dat, ts_download, sha256_download, dl_status = download_flunet_data(FLUNET_DATA_URL=FLUNET_DATA_URL)

# pre-process
out_li = prepare_flunet_data(df_dat, PARAM_LI_1, ts_download, sha256_download, dl_status)

# output objects
len(out_li.keys()) # should have 12 items

# pass-through from args 
out_li["ts_download"]
out_li["sha256_download"]
out_li["dl_status"]

# large df with all rows and subset of columns + new derived columns
out_li["df_data"].shape 

# Trend (PERC_CHANGE) 
out_li["df_trace_ma"].shape # df with only recent values - to make mini-trace plots
out_li["trace_x_range_ma"] # date range in df_trace_ma
out_li["stats_x_range_ma"] # date range used to derive metric (PERC_CHANGE)
out_li["df_metri_ma"].shape # df with metric values (PERC_CHANGE)

# Burden (REL_BURDEN)
out_li["df_trace_bl"].shape # df with only recent values - to make mini-trace plots
out_li["trace_x_range_bl"] # date range in df_trace_bl
out_li["stats_x_range_bl"] # date range used to derive metric (REL_BURDEN)
out_li["df_metri_bl"].shape # df with metric (REL_BURDEN)












