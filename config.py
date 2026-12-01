#--------------------             
# Author : Serge Zaugg
# Description : config file for global app's parameters 
#--------------------

from streamlit import session_state as ss

FLUNET_DATA_URL = "https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv"
# FLUNET_DATA_URL = "https://xmart-api-public.who.int/blablabal=csv" # intentional wrong path for dev 

FLUNET_META_URL = "https://xmart-api-public.who.int/FLUMART/VIW_FLU_METADATA?$format=csv&$filter=contains(DatasetName,%20%27FluNet%27)"

