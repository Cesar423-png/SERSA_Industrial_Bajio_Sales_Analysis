"""
visualization.py
================
Reusable plot functions for the SERSA Sales Analysis.
Used by: 03_eda_sales_analysis.ipynb, 04_profit_analysis.ipynb, 05_pareto_analysis.ipynb
"""

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import pandas as pd


# ─────────────────────────────────────────────────────────────────────────────
# Style defaults
# ─────────────────────────────────────────────────────────────────────────────
BLUE   = "#2563EB"
GREEN  = "#16A34A"
PURPLE = "#7C3AED"
GRAY   = "#9CA3AF"


def plot_monthly_trend(monthly: pd.DataFrame,
                       price_col: str = "Price",
                       profit_col: str = "Profit",
                       save_path: str = None) -> None:
    """
    Plots monthly Revenue and Profit as dual line charts.

    Parameters
    ----------
    monthly : pd.DataFrame
        Monthly aggregated DataFrame with datetime index.
    save_path : str, optional
        If provided, saves the figure to this path.
    """
    fig, axes = plt.subplots(2, 1, figsize=(14, 8), sharex=True)

    axes[0].plot(monthly.index, monthly[price_col],
                 color=BLUE, linewidth=1.8, marker="o", markersize=3)
    axes[0].set_title("Monthly Revenue (MXN)", fontsize=13, fontweight="bold")
    axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))

    axes[1].plot(monthly.index, monthly[profit_col],
                 color=GREEN, linewidth=1.8, marker="o", markersize=3)
    axes[1].set_title("Monthly Profit (MXN)", fontsize=13, fontweight="bold")
    axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, bbox_inches="tight")
    plt.show()


def plot_top_products(top_revenue: pd.DataFrame,
                      top_frequency: pd.DataFrame,
                      n: int = 15,
                      save_path: str = None) -> None:
    """
    Plots top N products by revenue and by transaction count side by side.

    Parameters
    ----------
    top_revenue : pd.DataFrame
        DataFrame with columns SKU and Total Revenue, sorted descending.
    top_frequency : pd.DataFrame
        DataFrame with columns SKU and Transactions, sorted descending.
    n : int
        Number of top products to display. Default: 15.
    save_path : str, optional
        If provided, saves the figure to this path.
    """
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    sns.barplot(data=top_revenue.head(n), x="Total Revenue", y="SKU",
                palette="Blues_r", ax=axes[0])
    axes[0].set_title(f"Top {n} SKUs by Revenue", fontsize=13, fontweight="bold")
    axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
    axes[0].set_xlabel("Total Revenue (MXN)")
    axes[0].set_ylabel("")

    sns.barplot(data=top_frequency.head(n), x="Transactions", y="SKU",
                palette="Greens_r", ax=axes[1])
    axes[1].set_title(f"Top {n} SKUs by Transaction Count", fontsize=13, fontweight="bold")
    axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x/1e3:.0f}K"))
    axes[1].set_xlabel("Number of Transactions")
    axes[1].set_ylabel("")

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, bbox_inches="tight")
    plt.show()


def plot_pareto_chart(pareto_df: pd.DataFrame,
                      value_label: str = "Revenue",
                      color: str = None,
                      n: int = 30,
                      ax=None,
                      save_path: str = None) -> None:
    """
    Plots a Pareto chart with bars (individual share) and a cumulative line.

    Parameters
    ----------
    pareto_df : pd.DataFrame
        Output of metrics.build_pareto().
    value_label : str
        Label for the value axis (e.g. 'Revenue' or 'Profit').
    color : str
        Bar color. Defaults to BLUE for Revenue, GREEN for Profit.
    n : int
        Number of top SKUs to display. Default: 30.
    ax : matplotlib Axes, optional
        Axes to plot on. If None, creates a new figure.
    save_path : str, optional
        If provided, saves the figure to this path.
    """
    bar_color = color or (BLUE if "Revenue" in value_label else GREEN)
    top = pareto_df.head(n)

    if ax is None:
        fig, ax = plt.subplots(figsize=(14, 5))
        standalone = True
    else:
        standalone = False

    ax_twin = ax.twinx()
    ax.bar(range(len(top)), top["Individual_Share"], color=bar_color, alpha=0.8)
    ax_twin.plot(range(len(top)), top["Cumulative_Pct"],
                 color="red", linewidth=2, marker="o", markersize=3)
    ax_twin.axhline(80, color="gray", linestyle="--", linewidth=1)
    ax.set_xticks(range(len(top)))
    ax.set_xticklabels(top["SKU"], rotation=90, fontsize=7)
    ax.set_title(f"Pareto Chart — {value_label} (Top {n} SKUs)",
                 fontsize=12, fontweight="bold")
    ax.set_ylabel(f"Individual {value_label} Share (%)")
    ax_twin.set_ylabel(f"Cumulative {value_label} (%)")
    ax_twin.set_ylim(0, 105)

    if standalone:
        plt.tight_layout()
        if save_path:
            plt.savefig(save_path, bbox_inches="tight")
        plt.show()


def plot_client_bars(client_df: pd.DataFrame,
                     save_path: str = None) -> None:
    """
    Plots Revenue, Profit, and Transactions by client as bar charts.

    Parameters
    ----------
    client_df : pd.DataFrame
        Output of metrics.client_summary(), reset_index() applied.
    save_path : str, optional
        If provided, saves the figure to this path.
    """
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    data = client_df.reset_index()

    sns.barplot(data=data, x="Company", y="Total_Revenue",
                palette="Blues_r", ax=axes[0])
    axes[0].set_title("Total Revenue by Client", fontsize=12, fontweight="bold")
    axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
    axes[0].set_xlabel("")
    axes[0].set_ylabel("MXN")

    sns.barplot(data=data, x="Company", y="Total_Profit",
                palette="Greens_r", ax=axes[1])
    axes[1].set_title("Total Profit by Client", fontsize=12, fontweight="bold")
    axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
    axes[1].set_xlabel("")
    axes[1].set_ylabel("MXN")

    sns.barplot(data=data, x="Company", y="Transactions",
                palette="Oranges_r", ax=axes[2])
    axes[2].set_title("Total Transactions by Client", fontsize=12, fontweight="bold")
    axes[2].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x/1e3:.0f}K"))
    axes[2].set_xlabel("")
    axes[2].set_ylabel("Transactions")

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, bbox_inches="tight")
    plt.show()
