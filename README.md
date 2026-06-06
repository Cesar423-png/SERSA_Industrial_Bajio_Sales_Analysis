# SERSA Industrial Bajío — Vending Machine Sales Analysis

End-to-end sales analysis of industrial vending machine operations for SERSA Industrial Bajío, covering 4 years of transaction data (April 2022 – April 2026) across 3 industrial clients and 92 unique SKUs in the Bajío region of Mexico.

The project covers data understanding, cleaning, exploratory analysis, profitability analysis, and Pareto concentration analysis, with outputs including an interactive Power BI dashboard.

> **Note on data:** Price values have been anonymized under a confidentiality agreement with SERSA Industrial Bajío. Each SKU was assigned a fixed reference price derived from recorded transaction history. The anonymized data is included in this repository so the full pipeline can be reproduced by cloning the repo and running the notebooks in order.

---

## Key Findings

- **$40M MXN in total revenue** and **$12M MXN in gross profit** generated across 639,568 transactions over 4 years.
- **Sustained revenue growth:** from $3.7M in 2022 to $14.6M in 2025 — a 294% increase over 3 full years.
- **The 80/20 rule holds precisely:** 25% of the catalog (23 out of 92 SKUs) generates 80% of total revenue and profit.
- **Revenue ≠ Transaction frequency:** The top revenue SKU (`UVS4040`) ranks 8th by transaction count, while the most dispensed SKU (`SFPUG111VMT`, 82K transactions) ranks 2nd by revenue.
- **Lear presents extreme concentration risk:** 4 SKUs cover 80% of its revenue, with a single product accounting for 41.2% — the highest single-SKU dependency observed.
- **Draxton is the most profitable client per transaction** ($28.13 avg profit/txn) despite having the fewest transactions; Lear generates the most machine interactions but the lowest profit efficiency ($8.56 avg profit/txn).

---

## Interactive Dashboard

> Power BI dashboard link coming soon.

---

## Project Structure

```
SERSA_Industrial_Bajio_Sales_Analysis/
├── data/
│   ├── raw/           ← anonymized source files
│   └── processed/     ← pipeline outputs
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda_sales_analysis.ipynb
│   ├── 04_profit_analysis.ipynb
│   └── 05_pareto_analysis.ipynb
├── src/
│   ├── cleaning.py
│   ├── transformations.py
│   ├── metrics.py
│   └── visualization.py
├── dashboard/
│   └── powerbi/
├── outputs/
│   ├── figures/
│   ├── reports/
│   └── tables/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Clients in Scope

| Client | Industry | Unique SKUs | Avg Ticket |
|--------|----------|-------------|------------|
| Draxton | Metal casting | 40 | $93.76 MXN |
| Evercast | Manufacturing | 38 | $75.72 MXN |
| Lear | Automotive | 32 | $28.55 MXN |

---

## Notebook Overview

| # | Notebook | Description |
|---|----------|-------------|
| 01 | `01_data_understanding` | Load raw CSVs, inspect structure, document anomalies, export to processed |
| 02 | `02_data_cleaning` | Parse dates, currency conversion (USD→MXN for LEAR-exclusive SKUs), normalize columns, compute Profit, concatenate into `master_sales.csv` |
| 03 | `03_eda_sales_analysis` | Revenue and profit KPIs, temporal trends, product and client segmentation, preliminary concentration |
| 04 | `04_profit_analysis` | Profitability distribution, client efficiency, strategic product classification (Core / Premium / Commodity / Marginal) |
| 05 | `05_pareto_analysis` | Full Pareto construction, concentration thresholds, per-client concentration, dependency risk assessment |

---

## How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/Cesar423-png/SERSA_Industrial_Bajio_Sales_Analysis.git
   cd SERSA_Industrial_Bajio_Sales_Analysis
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the notebooks in order** from the `notebooks/` folder:
   ```
   01 → 02 → 03 → 04 → 05
   ```
   All paths are relative — no configuration needed as long as notebooks are opened from within the `notebooks/` directory.

---

## Tech Stack

- **Python 3.14** — pandas, matplotlib, seaborn
- **Jupyter Notebook**
- **Power BI** — interactive dashboard

---

## Author

Cesar Enrique Banda Martinez — [LinkedIn](https://www.linkedin.com/in/c%C3%A9sar-banda-79b6b3262/?locale=en_US) · [GitHub](https://github.com/Cesar423-png)