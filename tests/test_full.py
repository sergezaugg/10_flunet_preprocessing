#--------------------             
# Author : Serge Zaugg
# Description : flunet preprocessing
# run locally : streamlit run stmain.py
#--------------------

# from src.flunet_preproc import download_flunet_data, prepare_flunet_data
# pip install -e .
from flunet_preproc import download_flunet_data, prepare_flunet_data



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

#------------------------------
# download and pre-process (do once)
df_dat, ts_download, sha256_download, dl_status = download_flunet_data(FLUNET_DATA_URL = FLUNET_DATA_URL)
output_li = prepare_flunet_data(df_dat, par = param_li, ts_today = ts_download)

output_li.keys()



