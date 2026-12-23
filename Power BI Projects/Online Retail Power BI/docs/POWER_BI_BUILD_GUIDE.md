# Power BI Build Guide

## Step 1 - Load the tables

In Power BI Desktop, select **Get data > Text/CSV** and load the five files from `data/processed`:

1. `fact_transactions.csv`
2. `dim_date.csv`
3. `dim_product.csv`
4. `dim_customer.csv`
5. `dim_country.csv`

Choose **Transform Data** instead of loading immediately.

## Step 2 - Confirm data types

- Identifiers (`InvoiceNo`, `StockCode`, `CustomerID`) -> Text
- `DateKey`, `CountryKey`, `Hour`, `Quantity` -> Whole number
- `InvoiceDate` -> Date/Time
- `Date` -> Date
- `UnitPrice`, `NetAmount`, `SaleAmount`, `ReturnAmount` -> Decimal number
- Boolean flags -> True/False

## Step 3 - Build relationships

- `dim_date[DateKey]` 1 -> * `fact_transactions[DateKey]`
- `dim_product[StockCode]` 1 -> * `fact_transactions[StockCode]`
- `dim_customer[CustomerID]` 1 -> * `fact_transactions[CustomerID]`
- `dim_country[CountryKey]` 1 -> * `fact_transactions[CountryKey]`

Use single-direction filtering from dimension to fact. Mark `dim_date` as the date table using its `Date` column.

## Step 4 - Create measures

Create a blank `Measures` table and add the measures in `docs/DAX_MEASURES.md`.

## Step 5 - Build the report pages

### Online Retail Sales Overview

- KPI cards: Net Sales, Known Customers, Return Value, Average Order Value, Gross Orders, Return Rate, and Gross Sales
- Bar chart: Net Sales by Country
- Bar chart: Top 10 Products by Net Sales
- Dual-axis line chart: Monthly Net Sales and Return Rate
- Slicers: Date and Country

### Product Performance Analysis

- KPI cards: Net Sales, Return Value, Gross Orders, and Return Rate
- Bar chart: Top 10 Products by Return Value
- Product detail table with return-rate conditional formatting
- Slicers: Date, Country, and ProductName

### Customer Analysis

- KPI cards: Known Customers, Customer Net Sales, Customer Sales Share, Average Sales per Customer, Repeat Customers, and Repeat Customer Rate
- Customer performance detail table
- Bar chart: Top 10 Customers by Net Sales
- Line chart: Monthly Active Customers
- Slicers: Date and Country

Use blue for sales, orange/red for return exceptions, and consistent page-navigation and clear-filter buttons across all three pages.
