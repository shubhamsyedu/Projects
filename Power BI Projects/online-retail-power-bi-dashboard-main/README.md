# Online Retail Analytics Dashboard

An end-to-end Power BI portfolio project that transforms 541,909 UK online-retail transaction lines into an interactive three-page dashboard for sales, returns, product performance, and customer behaviour.

[Download the `.pbix` report — Power BI Desktop required](https://github.com/MengxiDai/online-retail-power-bi-dashboard/raw/refs/heads/main/powerbi/Online_Retail_Analytics.pbix)

## Project summary

This project was built to replace fragmented transaction-level reporting with a management-ready view of commercial performance. Raw invoice data was cleaned and modelled into a star schema, then translated into reusable DAX measures and three interactive report pages.

- **Challenge:** More than 500,000 sales and cancellation lines made it difficult to track revenue, returns, product exceptions, and customer concentration consistently.
- **Approach:** Separate gross sales, valid net sales, return activity, and identified-customer transactions through explicit business rules.
- **Solution:** Create a three-page Power BI report with shared date and country filters, KPI cards, Top-N analysis, exception formatting, and page navigation.
- **Outcome:** The finished dashboard summarizes £10.67M in gross sales, £9.77M in net sales, 19,960 orders, and £896.81K in returns while exposing the products, countries, months, and customers driving those results.

## Executive overview

![Executive overview dashboard](images/executive-overview.png)

The overview page gives management a concise view of commercial performance and operational exceptions. It combines headline KPIs with country, product, and monthly-trend analysis.

### Key results

| KPI | Result |
| --- | ---: |
| Net Sales | £9.77M |
| Gross Sales | £10.67M |
| Return Value | £896.81K |
| Gross Orders | 19,960 |
| Known Customers | 4,372 |
| Average Order Value | £534.40 |
| Return Rate | 8.4% |
| Identified-customer Net Sales | £8.30M |
| Identified-customer Sales Share | 85.0% |
| Repeat Customer Rate | 65.1% |

## Product performance

![Product performance dashboard](images/product-analysis.png)

The product page identifies the items and administrative transaction types responsible for the greatest return value. A detailed product table combines net sales, order volume, return value, and return rate, with conditional formatting to surface exceptions quickly.

## Customer analysis

![Customer analysis dashboard](images/customer-analysis.png)

The customer page focuses on known-customer revenue, repeat purchasing, customer-level return behaviour, monthly active customers, and concentration among the highest-value customers. Transactions without a customer identifier remain in the overall business metrics but are excluded from customer-specific calculations.

## Business questions

This dashboard was designed to answer:

1. How are sales and return rates changing over time?
2. Which countries and products contribute the most net sales?
3. Where is return value concentrated?
4. Which customers contribute the most value?
5. How much business comes from repeat customers?

## Selected findings

- The United Kingdom accounts for the dominant share of net sales, creating meaningful geographic concentration.
- Net sales accelerate sharply in the final months of the reporting period.
- Returns total £896.81K, equivalent to 8.4% of gross sales.
- High return value is concentrated in a small number of merchandise and administrative transaction categories, making them suitable targets for investigation.
- Identified customers contribute £8.30M, or 85.0% of total net sales.
- Repeat customers represent 65.1% of identified customers, indicating substantial repeat purchasing within the recorded customer base.
- A relatively small group of customers contributes a disproportionate share of identified-customer sales, creating both retention value and concentration risk.
- Missing customer identifiers are retained in company-level metrics while being deliberately excluded from customer-level KPIs.

## Data model

The report uses a star schema:

- `fact_transactions` — one row per invoice line
- `dim_date` — calendar and reporting attributes
- `dim_product` — stock code and standardized product description
- `dim_customer` — known-customer identifiers
- `dim_country` — country lookup

Each dimension has a one-to-many, single-direction relationship to `fact_transactions`. A dedicated measures table keeps business calculations organized.

## Data preparation

Python and pandas are used to prepare the source data before it is loaded into Power BI:

- remove rows with missing or blank product descriptions
- remove zero-quantity and non-positive-price records
- retain negative quantities and cancellation invoices for return analysis
- classify valid sales and returns/cancellations separately
- preserve transactions with unknown customer identifiers for overall reporting
- generate fact and dimension tables for the star schema

The reproducible preparation script is available at [`scripts/prepare_data.py`](scripts/prepare_data.py). Small sample tables are included in [`data/sample`](data/sample); the large raw and processed datasets are excluded from Git.

## Power BI techniques demonstrated

- Power Query data loading and type validation
- Star-schema data modelling
- Dedicated DAX measure table
- Date dimension and time-based analysis
- KPI cards and currency/percentage formatting
- Cross-filtering and reusable date/country slicers
- Page-navigation buttons and clear-filter controls
- Top-N product and customer rankings
- Conditional formatting for product and customer return rates
- Dual-axis monthly sales and return-rate analysis

The main DAX calculations are documented in [`docs/DAX_MEASURES.md`](docs/DAX_MEASURES.md), and the original build workflow is recorded in [`docs/POWER_BI_BUILD_GUIDE.md`](docs/POWER_BI_BUILD_GUIDE.md).

## Repository structure

```text
retail-operations-powerbi/
├── README.md
├── powerbi/
│   └── Online_Retail_Analytics.pbix
├── images/
│   ├── executive-overview.png
│   ├── product-analysis.png
│   └── customer-analysis.png
├── docs/
├── scripts/
└── data/sample/
```

## Data source and license

Chen, D. (2015). *Online Retail*. UCI Machine Learning Repository.  
DOI: https://doi.org/10.24432/C5BW33  
Dataset: https://archive.ics.uci.edu/dataset/352/online-retail

The dataset is distributed under the Creative Commons Attribution 4.0 International license (CC BY 4.0).

## How to view the report

1. Install Power BI Desktop.
2. Download [`Online_Retail_Analytics.pbix`](powerbi/Online_Retail_Analytics.pbix).
3. Open the file locally to use its slicers, navigation buttons, tooltips, and cross-filtering interactions.

The screenshots above provide a browser-friendly preview for viewers who do not have Power BI Desktop installed.
