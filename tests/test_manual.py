#--------------------             
# Author : Serge Zaugg
# Description : flunet preprocessing
# 
# run locally : streamlit run stmain.py
# from src.flunet_preproc import download_flunet_data, prepare_flunet_data
# pip install -e .
# pip install .
#--------------------

from flunet_preproc import download_flunet_data, prepare_flunet_data

FLUNET_DATA_URL = "https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv"
# FLUNET_DATA_URL = "https://xmart-api-public.who.int/blablabal=csv" # intentional wrong path for dev 

param_li = {
    # (1) advanced pre-processing (slope / percent change)
    "time_range_trace_ma" : 20, # 15
    "time_range_stats_ma" : 6, 
    "ma_bin_size" : 3, # 4
    "ma_degree" : 1,
    "ma_n_min" : 3, # min n to compute slope 
    # (2) advanced pre-processing (burden / above Baseline)
    "time_range_basli_bl" : 52*4,
    "time_range_trace_bl" : 20,
    "time_range_stats_bl" : 6,
    "quantile_val" : 0.50, # 0.65 # originally 0.65
    "mad_factor" : 0.5,
    "tol_thld" : 10, # 10
    "na_thld" : 0.40, # tolerance for prop NAs 
    "bl_n_min" : 3
}

# download and pre-process
df_dat, ts_download, sha256_download, dl_status = download_flunet_data(FLUNET_DATA_URL = FLUNET_DATA_URL)

output_li = prepare_flunet_data(df_dat, par = param_li, ts_today = ts_download)
output_li.keys()


import pandas as pd
pd.set_option("display.max_rows", 300)


output_li['df_metri_merged'][['COUNTRY', 'ORIGIN_SOURCE',  'N_VALID', 'REL_BURDEN' , 'PERC_CHANGE',]].sort_values('N_VALID').head(40)

output_li['df_metri_merged'].columns




# -------------------------

df_dat.shape



output_li.keys()


output_li['df_data'].shape


output_li['df_latest_data'].shape
output_li['df_latest_data'].columns




output_li['df_trace_ma'].shape
output_li['trace_x_range_ma']
output_li['stats_x_range_ma']

output_li['df_trace_bl'].shape
output_li['trace_x_range_bl']
output_li['stats_x_range_bl']

output_li['df_metri_merged'].shape
output_li['df_metri_merged'].columns





df_latest_data = output_li['df_latest_data']
df_metri_merged = output_li['df_metri_merged']


aa=44
