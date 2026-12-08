# --------------------
# Author : Serge Zaugg
# Description : preprocessing functions
# --------------------

import hashlib
from datetime import datetime
from io import BytesIO

import numpy as np
import pandas as pd
import requests

# -----------------------------
# download and initial prep


def download_flunet_data(FLUNET_DATA_URL):
    """Download FluNet data"""
    # step-by-step import
    try:
        response = requests.get(FLUNET_DATA_URL, timeout=60)
        response.raise_for_status()
        # Hash the original downloaded CSV bytes to get a pseudo version
        sha256 = hashlib.sha256(response.content).hexdigest()
        # Keep downloaded CSV in memory
        csv_data = BytesIO(response.content)
        # convert to DataFrame
        df_dat = pd.read_csv(
            csv_data, engine="c", on_bad_lines="skip", low_memory=False
        )
        # get a timestamp
        ts = datetime.now()  # .strftime("%Y-%m-%d %H:%M")
        data_source = "😊 Sucessfully downloaded"

    except (requests.RequestException, pd.errors.ParserError):
        # handle if not downloaded
        df_dat = pd.read_csv(
            "historical_data/VIW_FNT_20261003.csv",
            engine="c",
            on_bad_lines="skip",
            low_memory=False,
        )
        sha256 = hashlib.sha256(
            pd.util.hash_pandas_object(df_dat, index=True).values.tobytes()
        ).hexdigest()
        ts = datetime(2026, 10, 5, 12, 0, 0)
        data_source = "⚠️ Download failed — falling back to historical data"

    if df_dat.shape[1] != 53:
        # handle if download successful but content is shit (FLUNET_DATA_URL sometimes does it)
        df_dat = pd.read_csv(
            "historical_data/VIW_FNT_20261003.csv",
            engine="c",
            on_bad_lines="skip",
            low_memory=False,
        )
        sha256 = hashlib.sha256(
            pd.util.hash_pandas_object(df_dat, index=True).values.tobytes()
        ).hexdigest()
        ts = datetime(2026, 10, 5, 12, 0, 0)
        data_source = "⚠️ Download failed — falling back to historical data"

    return (df_dat, ts, sha256, data_source)


# -----------------------------
# helper functions (needed by several functions)


def keep_n_most_recent_weeks_2(df, ref_date, keep_n_weeks):
    """keep only n most recent weeks with respect to values in current df"""
    cutoff_week = ref_date - pd.Timedelta(weeks=keep_n_weeks, days=1)
    df = df[df["ISO_WEEKSTARTDATE"] > cutoff_week]
    # return time range
    xrange = [ref_date - pd.Timedelta(weeks=keep_n_weeks, days=1), ref_date]
    return df, xrange


# -----------------------------
# compute trend (slope)


def cond_expect_last_polyfit(y, deg=1):
    """
    Conditional expectaion at last week from polynomial regression.
    To be used by polyreg_by_country for curve smoothing
    """
    n = len(y)
    x = np.arange(n)
    coef = np.polyfit(x, y, deg)
    return np.polyval(coef, n - 1)


def polyreg_by_country_source(df, bin_size, deg):
    df = df.sort_values(["ORIGIN_SOURCE", "COUNTRY", "ISO_WEEKSTARTDATE"]).copy()
    df["INF_MA"] = (
        df.groupby(["ORIGIN_SOURCE", "COUNTRY"])["INF_ALL"]
        .rolling(bin_size, min_periods=bin_size)
        .apply(lambda y: cond_expect_last_polyfit(y, deg), raw=True)
        .reset_index(level=[0, 1], drop=True)
    )
    # ad-hoc corrections
    df.loc[df["INF_MA"] < 0.0, "INF_MA"] = 0.0  # replace neg val by 0.0
    return df


def get_recency_slope(df, n_min):
    """
    TBD
    """
    # keep most recent per country (legacy - probably not needed)
    df0 = df  # .sort_values("ISO_WEEKSTARTDATE", ascending=False).groupby("COUNTRY").head(n_weeks_for_slope)
    df0 = df0.sort_values(["COUNTRY", "ISO_WEEKSTARTDATE"], ascending=[True, False])
    # compute slope from linear regression
    df0["SLOPE"] = (
        df0.groupby("COUNTRY")
        .apply(
            lambda g: (
                np.polyfit(
                    (
                        g.loc[g["INF_MA"].notna(), "ISO_WEEKSTARTDATE"]
                        - g["ISO_WEEKSTARTDATE"].min()
                    ).dt.days
                    / 7,  # x normalize to 1 unit = week
                    g.loc[g["INF_MA"].notna(), "INF_MA"],  # that is y
                    1,  # degree 1 = linear regression
                )[0]  # this is b1 = slope
                # suppress output if n too small
                if g["INF_MA"].notna().sum() >= n_min
                else np.nan
            ),
            include_groups=False,
        )
        .reindex(df0["COUNTRY"])
        .to_numpy()
    )

    # keep only latest row per country
    df1 = (
        df0.sort_values("ISO_WEEKSTARTDATE", ascending=False).groupby("COUNTRY").head(1)
    )
    df1 = df1.sort_values(["COUNTRY"], ascending=[True])

    # prepare overview df for another use
    df_slopes_all = df1.sort_values("SLOPE", ascending=False)

    return df_slopes_all


def compute_recent_slope(
    df_data, ref_date, time_range_trace, time_range_stats, ma_bin_size, ma_degree, n_min
):
    """advanced pre-processing (Slope)"""
    df_ma = df_data  # .copy()
    df_ma = df_ma[["COUNTRY", "CNTRY", "ORIGIN_SOURCE", "ISO_WEEKSTARTDATE", "INF_ALL"]]
    df_ma, trace_x_range = keep_n_most_recent_weeks_2(
        df_ma, ref_date=ref_date, keep_n_weeks=time_range_trace
    )
    df_trace = polyreg_by_country_source(df_ma, bin_size=ma_bin_size, deg=ma_degree)
    # regression
    df0 = df_trace.copy()
    df0, stats_x_range = keep_n_most_recent_weeks_2(
        df0, ref_date=ref_date, keep_n_weeks=time_range_stats
    )
    df_metri = [
        get_recency_slope(df0[df0["ORIGIN_SOURCE"] == a], n_min=n_min)
        for a in ["SENTINEL", "NONSENTINEL", "NOTDEFINED"]
    ]
    df_metri = pd.concat(df_metri, ignore_index=True)
    return df_trace, trace_x_range, df_metri, stats_x_range


# -----------------------------
# compute burden (abv BL)


def get_baseline_threshold(df, q, na_thld):
    """
    fill-in 0.0 where "INF_ALL" is NA or make new row with "INF_ALL"=0.0 where WEEKSTARTDATE row is missing
    then compute quantile of "INF_ALL" for each "COUNTRY" x "ORIGIN_SOURCE"
    """
    df = df[
        ["ORIGIN_SOURCE", "COUNTRY", "CNTRY", "ISO_WEEKSTARTDATE", "INF_ALL"]
    ].copy()

    # Ensure one row per source × country × week
    df = df.groupby(["ORIGIN_SOURCE", "COUNTRY", "ISO_WEEKSTARTDATE"], as_index=False)[
        "INF_ALL"
    ].sum(min_count=1)

    # exclude groups with more than x% NAs
    prop_na = (
        df["INF_ALL"]
        .isna()
        .groupby([df["ORIGIN_SOURCE"], df["COUNTRY"]])
        .transform("mean")
    )
    df = df[prop_na <= na_thld].copy()

    # Add missing weeks in ISO_WEEKSTARTDATE and replace NA with 0
    df = (
        df.set_index("ISO_WEEKSTARTDATE")
        .groupby(["ORIGIN_SOURCE", "COUNTRY"])["INF_ALL"]
        .apply(
            lambda x: x.reindex(
                pd.date_range(x.index.min(), x.index.max(), freq="W-MON")
            ).fillna(0.0)
        )
        .rename("INF_ALL")
        .reset_index()
    )

    # get quantile-based thresholds and mad
    baseline_thlds = (
        df.groupby(["COUNTRY", "ORIGIN_SOURCE"])["INF_ALL"]
        .agg(
            INF_ALL_BASELINE=lambda s: s.quantile(q),
            INF_ALL_MAD=lambda s: (s - s.median()).abs().median(),
        )
        .reset_index()
    )

    # return
    return baseline_thlds


def compute_recent_level(
    df_data,
    ref_date,
    time_range_basli,
    time_range_trace,
    time_range_stats,
    quantile_val,
    tol_thld,
    na_thld,
    mad_factor,
    n_min,
):
    """ """
    df_bl = df_data  # .copy()
    # keep only recent values to compute baseline
    df_bl, _ = keep_n_most_recent_weeks_2(
        df_bl, ref_date=ref_date, keep_n_weeks=time_range_basli
    )
    # get baseline (for all countries)
    bl_thld = get_baseline_threshold(df_bl, quantile_val, na_thld)
    # reduce to fewer recent weeks for trace plots
    df_trace, trace_x_range = keep_n_most_recent_weeks_2(
        df_bl, ref_date=ref_date, keep_n_weeks=time_range_trace
    )
    # reduce even fewer recent weeks for recent stats (below)
    df00, stats_x_range = keep_n_most_recent_weeks_2(
        df_trace, ref_date=ref_date, keep_n_weeks=time_range_stats
    )
    # merge-in baseline threshold
    df00 = df00.merge(bl_thld, on=["COUNTRY", "ORIGIN_SOURCE"], how="left")
    # get stats to display in metric boxes
    df_metri = (
        df00
        # remove country when all-na for "INF_ALL"
        .loc[
            df00.groupby(["COUNTRY", "ORIGIN_SOURCE"])["INF_ALL"]
            .transform("count")
            .gt(0)
        ]
        .assign(
            ABOVE_BASELINE=lambda x: x["INF_ALL"] >= x["INF_ALL_BASELINE"]
        )  # create boolean for 'above bl'
        .groupby(
            ["COUNTRY", "ORIGIN_SOURCE"], as_index=False
        )  # extract summaries by group
        .agg(
            N_ABOVE_BASELINE=("ABOVE_BASELINE", "sum"),
            N_VALID=("INF_ALL", "count"),  # NEW - get number of non-NA INF_ALL rows
            INF_ALL_QUANT=("INF_ALL_BASELINE", "first"),
            INF_ALL_MAD=("INF_ALL_MAD", "first"),
            ISO_WEEKSTARTDATE=("ISO_WEEKSTARTDATE", "max"),
            CNTRY=("CNTRY", "first"),
            MEAN_INF=("INF_ALL", "mean"),  #
        )
        .sort_values("N_ABOVE_BASELINE", ascending=False)  # sort
    )

    # baseline v3
    df_metri["INF_ALL_BASELINE"] = df_metri["INF_ALL_QUANT"] + (
        mad_factor * df_metri["INF_ALL_MAD"]
    )

    # apply tolerance, to have all thlds above zero
    df_metri.loc[df_metri["INF_ALL_BASELINE"] < tol_thld, "INF_ALL_BASELINE"] = tol_thld

    # get simple mean base metric of burden
    df_metri["REL_BURDEN"] = df_metri["MEAN_INF"] / df_metri["INF_ALL_BASELINE"]

    # suppress output if n too small
    df_metri.loc[df_metri["N_VALID"] < n_min, "REL_BURDEN"] = pd.NA

    return (df_trace, trace_x_range, df_metri, stats_x_range)


# -----------------------------
# wrap all preprocess to prepare_flunet_data()


def preprocess_flunet_data(df):
    """pre-process FluNet dataframe : select variable, rename, convert formats"""
    # select only relevant columns
    columns = [
        "WHOREGION",
        "FLUSEASON",
        "ITZ",
        "COUNTRY_AREA_TERRITORY",
        "ORIGIN_SOURCE",
        "COUNTRY_CODE",
        "ISO_YEAR",
        "ISO_WEEK",
        "ISO_WEEKSTARTDATE",
        "SPEC_PROCESSED_NB",
        "INF_A",
        "INF_B",
        "INF_ALL",
    ]
    df = df[columns].copy()
    # re-name variables
    df = df.rename(columns={"COUNTRY_CODE": "COUNTRY"})
    df = df.rename(columns={"COUNTRY_AREA_TERRITORY": "CNTRY"})
    # convert str to datetime
    df["ISO_WEEKSTARTDATE"] = pd.to_datetime(df["ISO_WEEKSTARTDATE"], errors="coerce")
    # shorten lon countrynames to 3 words
    df["COUNTRY"] = df["COUNTRY"].str.split().str[:3].str.join(" ")
    # shorten itz levels
    df["ITZ"] = df["ITZ"].str.replace("FLU_", "", regex=False)
    # set na where INF_ALL > SPEC_PROCESSED_NB
    df.loc[df["INF_ALL"] > df["SPEC_PROCESSED_NB"], "SPEC_PROCESSED_NB"] = pd.NA
    # compute positivity
    df["POSITIVITY"] = np.where(
        df["SPEC_PROCESSED_NB"] >= 10,
        (100 * df["INF_ALL"] / df["SPEC_PROCESSED_NB"]),
        np.nan,
    )
    # remove dups
    df = df.drop_duplicates(
        subset=["COUNTRY", "ORIGIN_SOURCE", "ISO_WEEKSTARTDATE"], keep="last"
    )
    # sort nicely
    df = df.sort_values(by=["COUNTRY", "ORIGIN_SOURCE", "ISO_WEEKSTARTDATE"])
    return df


def get_latest_date_per_group(df, ts_today):
    """
    Get latest date of available data per COUNTRY and ORIGIN_SOURCE
    """
    df = df[
        [
            "COUNTRY",
            "ORIGIN_SOURCE",
            "WHOREGION",
            "FLUSEASON",
            "ISO_WEEKSTARTDATE",
            "INF_ALL",
        ]
    ]
    df = df.dropna(subset=["INF_ALL"])
    df = df.loc[
        df.dropna(subset=["ISO_WEEKSTARTDATE"])
        .groupby(["COUNTRY", "ORIGIN_SOURCE"])["ISO_WEEKSTARTDATE"]
        .idxmax()
    ]
    df = df.drop(columns=["INF_ALL"])
    # derive variable and convert types
    df["days_since"] = (ts_today - df["ISO_WEEKSTARTDATE"]).dt.days
    df["Latest date"] = df["ISO_WEEKSTARTDATE"].dt.strftime("%Y-%m-%d")
    return df


def compute_percent_change(dfma_temp, dfbl_temp):
    # drop rows where metric is NA
    dfma_temp = dfma_temp.dropna(subset=["SLOPE"])
    dfbl_temp = dfbl_temp.dropna(subset=["INF_ALL_BASELINE"])
    # keep min cols subset for merge
    dfbl_temp = dfbl_temp[["COUNTRY", "ORIGIN_SOURCE", "INF_ALL_BASELINE"]]
    # merge "INF_ALL_BASELINE" into dfma_temp
    dfmerged = dfma_temp.merge(dfbl_temp, on=["COUNTRY", "ORIGIN_SOURCE"], how="inner")
    # compute percent change
    dfmerged["PERC_CHANGE"] = (
        100 * (dfmerged["SLOPE"] / (dfmerged["INF_ALL_BASELINE"]))
    ).round(1)
    return dfmerged


def prepare_flunet_data(df_dat, par, ts_today):

    df_data = preprocess_flunet_data(df=df_dat)

    # initialize data dependent objects in ss
    df_latest_data = get_latest_date_per_group(df_data, ts_today=ts_today)

    # remove all data that is too old already here
    mask = df_latest_data[["COUNTRY", "ORIGIN_SOURCE", "days_since"]]
    # mask = mask[mask['days_since'] <= (par["nw_global"] )*7] #
    mask = mask[
        mask["days_since"]
        <= (max(par["time_range_stats_bl"], par["time_range_stats_ma"])) * 7
    ]
    df_data = df_data.merge(mask, on=["COUNTRY", "ORIGIN_SOURCE"], how="right")

    # (1) advanced pre-processing (Slope)
    obj = compute_recent_slope(
        df_data=df_data,
        # time frames
        ref_date=ts_today,
        time_range_trace=par["time_range_trace_ma"],
        time_range_stats=par["time_range_stats_ma"],
        # smoother
        ma_bin_size=par["ma_bin_size"],
        ma_degree=par["ma_degree"],
        n_min=par["ma_n_min"],
    )

    df_trace_ma, trace_x_range_ma, dfma_temp, stats_x_range_ma = obj  # unwrap

    # (2) advanced pre-processing (Flu Burden above Baseline)
    obj = compute_recent_level(
        df_data=df_data,
        # time frames
        ref_date=ts_today,
        time_range_basli=par["time_range_basli_bl"],
        time_range_trace=par["time_range_trace_bl"],
        time_range_stats=par["time_range_stats_bl"],
        # params for baseline thdl
        quantile_val=par["quantile_val"],
        tol_thld=par["tol_thld"],
        na_thld=par["na_thld"],
        mad_factor=par["mad_factor"],
        n_min=par["bl_n_min"],
    )

    df_trace_bl, trace_x_range_bl, dfbl_temp, stats_x_range_bl = obj  # unwrap

    # (3) combine bl and slope to compute PERC_CHANGE
    dfma_temp = compute_percent_change(dfma_temp, dfbl_temp)

    # keep onyl rows with a valid value of REL_BURDEN
    dfbl_temp = dfbl_temp.dropna(subset=["REL_BURDEN"])

    # (4) derive new indicator columns for 'COMBINED' = 'MAXCOMBINE'
    dfbl_temp["rel_burden_is_max"] = dfbl_temp["REL_BURDEN"].eq(
        dfbl_temp.groupby("COUNTRY")["REL_BURDEN"].transform("max")
    )
    dfma_temp["perc_change_is_max"] = dfma_temp["PERC_CHANGE"].eq(
        dfma_temp.groupby("COUNTRY")["PERC_CHANGE"].transform("max")
    )

    output_li = {
        "df_data": df_data,
        # "df_latest_data" : df_latest_data,
        "df_trace_ma": df_trace_ma,
        "trace_x_range_ma": trace_x_range_ma,
        "stats_x_range_ma": stats_x_range_ma,
        "df_trace_bl": df_trace_bl,
        "trace_x_range_bl": trace_x_range_bl,
        "stats_x_range_bl": stats_x_range_bl,
        # "df_metri_merged" : df_metri_merged,
        "df_metri_ma": dfma_temp,
        "df_metri_bl": dfbl_temp,
    }

    return output_li
