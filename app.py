#--------------------             
# Author : Serge Zaugg
# Description : flunet preprocessing
# run locally : streamlit run stmain.py
#--------------------

import pandas as pd
from pathlib import Path
from src.utils_preproc import download_flunet_data, preprocess_flunet_data, get_latest_date_per_group
from src.utils_preproc import compute_recent_slope, compute_recent_level, combine_bl_and_slope_summaries
pd.set_option('display.max_rows', 500)


FLUNET_DATA_URL = "https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv"
# FLUNET_DATA_URL = "https://xmart-api-public.who.int/blablabal=csv" # intentional wrong path for dev 



param_li = {
    "max_countries_in_plots" : 20,
    "nw_global" : 6, # weeks from ref to be used for stats 
    "top_n" : 5, # how much to show in 'top' pages
    # (1) advanced pre-processing (slope / percent change)
    "nw_ma" : 20, # 15
    "ma_bin_size" : 3, # 4
    "ma_degree" : 1,
    "nw_slo" : 6, 
    # (2) advanced pre-processing (burden / above Baseline)
    "time_range_basli" : 52*4,
    "quantile_val" : 0.50, # 0.65 # originally 0.65
    "mad_factor" : 0.5,
    "tol_thld" : 10, # 10
    "na_thld" : 0.40, # tolerance for prop NAs 
    "time_range_trace" : 24,
    "time_range_stats" : 6
}






def prepare_flunet_data(df_dat, par, ts_today):

    df_data = preprocess_flunet_data(df = df_dat)

    # initialize data dependent objects in ss
    df_latest_data = get_latest_date_per_group(df_data, ts_today = ts_today)

    # remove all data that is too old already here 
    mask = df_latest_data[['COUNTRY', 'ORIGIN_SOURCE', 'days_since']]
    mask = mask[mask['days_since'] <= (par["nw_global"] )*7] # 
    df_data = df_data.merge(mask, on=["COUNTRY", "ORIGIN_SOURCE"], how="right")

    #------------------------------
    # advanced pre-processing

    # (1) advanced pre-processing (Slope)
    obj = compute_recent_slope(df_data, par["nw_ma"] , par["ma_bin_size"], par["ma_degree"], par["nw_slo"], ts_today)

    df_trace_ma, trace_x_range_ma, dfma_temp, stats_x_range_ma = obj # unwrap

    # (2) advanced pre-processing (Flu Burden above Baseline)
    obj = compute_recent_level(df_data, par["time_range_basli"], par["quantile_val"], 
                               par["tol_thld"], par["na_thld"], par["time_range_trace"], 
                               par["time_range_stats"], ts_today, par["mad_factor"])
    
    df_trace_bl, trace_x_range_bl, dfbl_temp, stats_x_range_bl = obj # unwrap

    # (3) combine bl and slope summaries
    df_metri_merged = combine_bl_and_slope_summaries(dfma_temp, dfbl_temp)

    # (4) derive new indicator columns for 'COMBINED' = 'MAXCOMBINE'
    df_metri_merged["rel_burden_is_max"] = (df_metri_merged["REL_BURDEN"].eq(
        df_metri_merged.groupby("COUNTRY")["REL_BURDEN"].transform("max")))

    df_metri_merged["perc_change_is_max"] = (df_metri_merged["PERC_CHANGE"].eq(
        df_metri_merged.groupby("COUNTRY")["PERC_CHANGE"].transform("max")))


    output_li = {
        "df_data" : df_data,
        "df_latest_data" : df_latest_data,
        "df_trace_ma" : df_trace_ma,
        "trace_x_range_ma" : trace_x_range_ma,
        "stats_x_range_ma" : stats_x_range_ma,
        "df_trace_bl" : df_trace_bl,
        "trace_x_range_bl" : trace_x_range_bl,
        "stats_x_range_bl" : stats_x_range_bl,
        "df_metri_merged" : df_metri_merged,
    }

    return output_li





#------------------------------
# download and pre-process (do once)
df_dat, ts_download, sha256_download, dl_status = download_flunet_data(FLUNET_DATA_URL = FLUNET_DATA_URL)

output_li = prepare_flunet_data(df_dat, par = param_li, ts_today = ts_download)




output_li.keys()










































