"""
transformations.py
==================
Reusable feature engineering and transformation functions.
Used by: 02_data_cleaning.ipynb, 04_profit_analysis.ipynb, 05_pareto_analysis.ipynb
"""

import pandas as pd


def classify_product_strategy(df: pd.DataFrame,
                               ticket_col: str = "Avg_Ticket",
                               txn_col: str = "Transactions") -> pd.Series:
    """
    Classifies products into 4 strategic categories based on
    average ticket size vs. transaction volume, split at median.

    Categories:
        - High Value / High Volume  : ticket >= median AND volume >= median
        - Premium (low frequency)   : ticket >= median AND volume < median
        - Commodity (high frequency): ticket < median  AND volume >= median
        - Marginal                  : ticket < median  AND volume < median

    Parameters
    ----------
    df : pd.DataFrame
        Product summary DataFrame with Avg_Ticket and Transactions columns.

    Returns
    -------
    pd.Series
        Series of category labels aligned with df index.
    """
    ticket_median = df[ticket_col].median()
    txn_median    = df[txn_col].median()

    def _classify(row):
        high_ticket = row[ticket_col] >= ticket_median
        high_volume = row[txn_col]    >= txn_median
        if high_ticket and high_volume:
            return "High Value / High Volume"
        elif high_ticket and not high_volume:
            return "Premium (low frequency)"
        elif not high_ticket and high_volume:
            return "Commodity (high frequency)"
        else:
            return "Marginal"

    return df.apply(_classify, axis=1)


def classify_pareto_tier(cumulative_pct: pd.Series) -> pd.Series:
    """
    Assigns a strategic tier to each SKU based on its cumulative
    revenue/profit contribution percentage.

    Tiers:
        - Core (Top 50%)       : cumulative_pct <= 50
        - Support (50-80%)     : 50 < cumulative_pct <= 80
        - Niche (80-95%)       : 80 < cumulative_pct <= 95
        - Low Impact (95-100%) : cumulative_pct > 95

    Parameters
    ----------
    cumulative_pct : pd.Series
        Cumulative percentage column from a Pareto DataFrame.

    Returns
    -------
    pd.Series
        Series of tier labels.
    """
    def _tier(val):
        if val <= 50:
            return "Core (Top 50%)"
        elif val <= 80:
            return "Support (50-80%)"
        elif val <= 95:
            return "Niche (80-95%)"
        else:
            return "Low Impact (95-100%)"

    return cumulative_pct.apply(_tier)


def get_lear_exclusive_skus(df_lear: pd.DataFrame,
                             df_evercast: pd.DataFrame,
                             df_draxton: pd.DataFrame,
                             sku_col: str = "Sku Proveedor") -> set:
    """
    Identifies SKUs present only in LEAR — not in EVERCAST or DRAXTON.
    These SKUs were originally billed in USD.

    Parameters
    ----------
    df_lear, df_evercast, df_draxton : pd.DataFrame
        Raw DataFrames for each client.
    sku_col : str
        Name of the SKU column.

    Returns
    -------
    set
        Set of LEAR-exclusive SKU values.
    """
    skus_evercast = set(df_evercast[sku_col].str.strip().unique())
    skus_draxton  = set(df_draxton[sku_col].str.strip().unique())
    skus_lear     = set(df_lear[sku_col].str.strip().unique())
    return skus_lear - skus_evercast - skus_draxton


def monthly_aggregation(df: pd.DataFrame,
                         price_col: str = "Price",
                         profit_col: str = "Profit",
                         exclude_current_month: bool = True) -> pd.DataFrame:
    """
    Resamples the DataFrame to monthly frequency, summing Price and Profit.
    Optionally excludes the current incomplete month.

    Parameters
    ----------
    df : pd.DataFrame
        Master sales DataFrame with datetime index.
    exclude_current_month : bool
        If True, drops the current month to avoid partial data. Default: True.

    Returns
    -------
    pd.DataFrame
        Monthly DataFrame with Price and Profit columns.
    """
    monthly = df.resample("ME")[[price_col, profit_col]].sum()
    if exclude_current_month:
        import pandas as pd
        monthly = monthly[
            monthly.index < pd.Timestamp.now().to_period("M").to_timestamp()
        ]
    return monthly
