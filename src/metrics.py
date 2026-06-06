"""
metrics.py
==========
Reusable KPI and metric calculation functions for the SERSA Sales Analysis.
Used by: 03_eda_sales_analysis.ipynb, 04_profit_analysis.ipynb, 05_pareto_analysis.ipynb
"""

import pandas as pd


def business_kpis(df: pd.DataFrame,
                  price_col: str = "Price",
                  profit_col: str = "Profit",
                  sku_col: str = "SKU",
                  company_col: str = "Company") -> dict:
    """
    Computes top-level business KPIs from the master sales DataFrame.

    Parameters
    ----------
    df : pd.DataFrame
        Master sales DataFrame.

    Returns
    -------
    dict
        Dictionary with keys: total_revenue, total_profit, total_transactions,
        unique_skus, unique_companies, avg_ticket, avg_profit, median_profit.
    """
    return {
        "total_revenue":      df[price_col].sum(),
        "total_profit":       df[profit_col].sum(),
        "total_transactions": len(df),
        "unique_skus":        df[sku_col].nunique(),
        "unique_companies":   df[company_col].nunique(),
        "avg_ticket":         df[price_col].mean(),
        "avg_profit":         df[profit_col].mean(),
        "median_profit":      df[profit_col].median(),
    }


def product_summary(df: pd.DataFrame,
                    price_col: str = "Price",
                    profit_col: str = "Profit",
                    sku_col: str = "SKU") -> pd.DataFrame:
    """
    Aggregates revenue, profit, transactions and avg ticket by SKU.

    Returns
    -------
    pd.DataFrame
        DataFrame indexed by SKU with columns:
        Total_Revenue, Total_Profit, Transactions, Avg_Ticket,
        Margin, Profit_Share, Revenue_Share.
    """
    summary = (
        df.groupby(sku_col)
        .agg(
            Total_Revenue=(price_col, "sum"),
            Total_Profit=(profit_col, "sum"),
            Transactions=(price_col, "count"),
            Avg_Ticket=(price_col, "mean")
        )
        .round(2)
    )
    summary["Margin"]        = (summary["Total_Profit"] / summary["Total_Revenue"]).round(4)
    summary["Profit_Share"]  = (summary["Total_Profit"] / summary["Total_Profit"].sum() * 100).round(2)
    summary["Revenue_Share"] = (summary["Total_Revenue"] / summary["Total_Revenue"].sum() * 100).round(2)
    return summary.sort_values("Total_Revenue", ascending=False)


def client_summary(df: pd.DataFrame,
                   price_col: str = "Price",
                   profit_col: str = "Profit",
                   company_col: str = "Company",
                   sku_col: str = "SKU") -> pd.DataFrame:
    """
    Aggregates revenue, profit, transactions and efficiency metrics by client.

    Returns
    -------
    pd.DataFrame
        DataFrame indexed by Company with columns:
        Total_Revenue, Total_Profit, Transactions, Unique_SKUs,
        Avg_Ticket, Avg_Profit_Txn, Median_Profit_Txn,
        Profit_Share, Revenue_Share.
    """
    summary = (
        df.groupby(company_col)
        .agg(
            Total_Revenue=(price_col, "sum"),
            Total_Profit=(profit_col, "sum"),
            Transactions=(price_col, "count"),
            Unique_SKUs=(sku_col, "nunique"),
            Avg_Ticket=(price_col, "mean"),
            Avg_Profit_Txn=(profit_col, "mean"),
            Median_Profit_Txn=(profit_col, "median")
        )
        .round(2)
        .sort_values("Total_Revenue", ascending=False)
    )
    summary["Profit_Share"]  = (summary["Total_Profit"] / summary["Total_Profit"].sum() * 100).round(2)
    summary["Revenue_Share"] = (summary["Total_Revenue"] / summary["Total_Revenue"].sum() * 100).round(2)
    return summary


def build_pareto(df: pd.DataFrame,
                 value_col: str,
                 sku_col: str = "SKU") -> pd.DataFrame:
    """
    Builds a Pareto table sorted by value_col descending,
    with cumulative percentage and individual share columns.

    Parameters
    ----------
    df : pd.DataFrame
        Master sales DataFrame.
    value_col : str
        Column to aggregate and sort by (e.g. 'Price' or 'Profit').

    Returns
    -------
    pd.DataFrame
        Pareto DataFrame with columns:
        SKU, Total, Individual_Share, Cumulative, Cumulative_Pct, SKU_Rank.
    """
    pareto = (
        df.groupby(sku_col)[value_col]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
        .rename(columns={value_col: "Total"})
    )
    pareto["Individual_Share"] = (pareto["Total"] / pareto["Total"].sum() * 100).round(2)
    pareto["Cumulative"]       = pareto["Total"].cumsum()
    pareto["Cumulative_Pct"]   = (pareto["Cumulative"] / pareto["Total"].sum() * 100).round(2)
    pareto["SKU_Rank"]         = range(1, len(pareto) + 1)
    return pareto


def concentration_thresholds(pareto_df: pd.DataFrame,
                             thresholds: list = [50, 60, 70, 80, 90]) -> dict:
    """
    Returns the number of SKUs needed to reach each revenue/profit threshold.

    Parameters
    ----------
    pareto_df : pd.DataFrame
        Output of build_pareto().
    thresholds : list
        List of percentage thresholds to evaluate.

    Returns
    -------
    dict
        {threshold: n_skus}
    """
    result = {}
    for t in thresholds:
        n = (pareto_df["Cumulative_Pct"] <= t).sum() + 1
        result[t] = n
    return result
