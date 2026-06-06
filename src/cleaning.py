"""
cleaning.py
===========
Reusable data cleaning functions for the SERSA Industrial Bajío Sales Analysis.
Used by: 02_data_cleaning.ipynb
"""

import pandas as pd

# Month name translation map (Spanish → English)
MONTHS_ES = {
    "enero": "January", "febrero": "February", "marzo": "March",
    "abril": "April", "mayo": "May", "junio": "June",
    "julio": "July", "agosto": "August", "septiembre": "September",
    "octubre": "October", "noviembre": "November", "diciembre": "December"
}


def parse_spanish_date(series: pd.Series) -> pd.Series:
    """
    Translates Spanish month names to English and parses to datetime.
    Handles format: '01 mayo 2026 13:09:09'

    Parameters
    ----------
    series : pd.Series
        Series of date strings in Spanish format.

    Returns
    -------
    pd.Series
        Parsed datetime Series. Unparseable values become NaT.
    """
    for es, en in MONTHS_ES.items():
        series = series.str.replace(es, en, case=False, regex=False)
    return pd.to_datetime(series, format="%d %B %Y %H:%M:%S", errors="coerce")


def convert_usd_to_mxn(df: pd.DataFrame,
                        sku_col: str,
                        price_col: str,
                        reference_skus: set,
                        exchange_rate: float = 18.25) -> pd.DataFrame:
    """
    Converts prices from USD to MXN for a specified set of SKUs.
    Used to normalize LEAR-exclusive SKUs billed in USD.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing the price column to convert.
    sku_col : str
        Name of the SKU column.
    price_col : str
        Name of the price column to convert.
    reference_skus : set
        Set of SKU values whose prices are in USD.
    exchange_rate : float
        USD to MXN exchange rate. Default: 18.25
        (average April 2022 – May 2026).

    Returns
    -------
    pd.DataFrame
        DataFrame with USD prices converted to MXN for the specified SKUs.
    """
    df = df.copy()
    mask = df[sku_col].isin(reference_skus)
    df.loc[mask, price_col] = (df.loc[mask, price_col] * exchange_rate).round(2)
    return df


def clean_and_prepare(df: pd.DataFrame,
                      company_name: str,
                      column_map: dict,
                      profit_margin: float = 0.30) -> pd.DataFrame:
    """
    Applies the full cleaning pipeline to a raw vending DataFrame.

    Steps:
        1. Strip whitespace from SKU column.
        2. Parse Spanish datetime and set as index.
        3. Retain and rename relevant columns.
        4. Cast Price to float64.
        5. Add Company tag.
        6. Compute Profit = Price * profit_margin.

    Parameters
    ----------
    df : pd.DataFrame
        Raw DataFrame loaded from data/processed/.
    company_name : str
        Name of the client company (Evercast, Lear, or Draxton).
    column_map : dict
        Mapping of original column names to renamed equivalents.
        Example: {"Sku Proveedor": "SKU", "Precio": "Price"}
    profit_margin : float
        Gross profit margin to apply. Default: 0.30 (confirmed by SERSA).

    Returns
    -------
    pd.DataFrame
        Cleaned DataFrame indexed by transaction datetime,
        with columns: SKU, Price, Company, Profit.
    """
    df = df.copy()

    # Strip whitespace from SKU
    sku_col = list(column_map.keys())[0]
    df[sku_col] = df[sku_col].str.strip()

    # Parse datetime index
    df["Fecha de Consumo"] = parse_spanish_date(df["Fecha de Consumo"])
    df = df.set_index("Fecha de Consumo")
    df.index.name = "Fecha de Consumo"

    # Column selection and renaming
    df = df[list(column_map.keys())].rename(columns=column_map)

    # Type casting
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce").astype("float64")

    # Company tag
    df["Company"] = company_name

    # Profit calculation
    df["Profit"] = (df["Price"] * profit_margin).round(2)

    return df
