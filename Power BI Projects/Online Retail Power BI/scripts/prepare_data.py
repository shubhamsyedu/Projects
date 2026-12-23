"""Prepare the UCI Online Retail dataset for a Power BI star schema.

The script downloads the official CC BY 4.0 source file when it is missing,
keeps cancellations/returns for operational analysis, removes unusable lines,
and exports a fact table plus four dimensions.
"""

from __future__ import annotations

import json
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
SAMPLE_DIR = PROJECT_ROOT / "data" / "sample"
RAW_XLSX = RAW_DIR / "Online Retail.xlsx"
DOWNLOAD_ZIP = RAW_DIR / "online-retail.zip"
SOURCE_URL = "https://archive.ics.uci.edu/static/public/352/online%2Bretail.zip"


def ensure_source() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    if RAW_XLSX.exists():
        return
    print(f"Downloading official source from {SOURCE_URL}")
    urllib.request.urlretrieve(SOURCE_URL, DOWNLOAD_ZIP)
    with zipfile.ZipFile(DOWNLOAD_ZIP) as archive:
        archive.extractall(RAW_DIR)


def most_common(series: pd.Series, fallback: str = "UNKNOWN") -> str:
    cleaned = series.dropna().astype(str).str.strip()
    cleaned = cleaned[cleaned.ne("")]
    if cleaned.empty:
        return fallback
    return str(cleaned.value_counts().index[0])


def product_group(description: str) -> str:
    text = str(description).upper()
    rules = [
        ("Seasonal", ("CHRISTMAS", "XMAS", "HALLOWEEN", "EASTER", "VALENTINE")),
        ("Kitchen & Dining", ("MUG", "CUP", "PLATE", "BOWL", "TEAPOT", "CUTLERY", "NAPKIN", "KITCHEN", "CAKE")),
        ("Home Decor", ("CANDLE", "LANTERN", "FRAME", "CLOCK", "LIGHT", "HEART", "DECORATION", "HOLDER")),
        ("Bags & Accessories", ("BAG", "PURSE", "WALLET", "UMBRELLA", "NECKLACE", "BRACELET")),
        ("Stationery", ("CARD", "PENCIL", "PEN ", "NOTEBOOK", "STICKER", "PAPER", "WRAP")),
        ("Toys & Gifts", ("TOY", "DOLL", "GAME", "PUZZLE", "GIFT", "TEDDY", "PARTY")),
    ]
    for label, keywords in rules:
        if any(keyword in text for keyword in keywords):
            return label
    return "Other"


def main() -> None:
    ensure_source()
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)

    raw = pd.read_excel(RAW_XLSX)
    raw_rows = len(raw)

    stats = {
        "source_url": "https://archive.ics.uci.edu/dataset/352/online-retail",
        "source_doi": "10.24432/C5BW33",
        "license": "CC BY 4.0",
        "raw_rows": int(raw_rows),
        "raw_columns": int(raw.shape[1]),
        "missing_description_rows": int(raw["Description"].isna().sum()),
        "missing_customer_rows": int(raw["CustomerID"].isna().sum()),
        "cancellation_invoice_rows": int(raw["InvoiceNo"].astype(str).str.upper().str.startswith("C").sum()),
        "negative_quantity_rows": int((raw["Quantity"] < 0).sum()),
        "nonpositive_price_rows": int((raw["UnitPrice"] <= 0).sum()),
        "date_min": str(pd.to_datetime(raw["InvoiceDate"]).min()),
        "date_max": str(pd.to_datetime(raw["InvoiceDate"]).max()),
        "countries_raw": int(raw["Country"].nunique()),
        "products_raw": int(raw["StockCode"].nunique()),
        "invoices_raw": int(raw["InvoiceNo"].nunique()),
    }

    clean = raw.copy()
    clean["Description"] = clean["Description"].astype("string").str.strip()
    clean = clean[
        clean["Description"].notna()
        & clean["Description"].ne("")
        & clean["UnitPrice"].gt(0)
        & clean["Quantity"].ne(0)
    ].copy()

    clean["InvoiceNo"] = clean["InvoiceNo"].astype(str).str.strip()
    clean["StockCode"] = clean["StockCode"].astype(str).str.strip()
    clean["CustomerID"] = clean["CustomerID"].astype("Int64").astype("string").fillna("UNKNOWN")
    clean["InvoiceDate"] = pd.to_datetime(clean["InvoiceDate"])
    clean["DateKey"] = clean["InvoiceDate"].dt.strftime("%Y%m%d").astype(int)
    clean["Hour"] = clean["InvoiceDate"].dt.hour.astype(int)
    clean["IsCancellation"] = (
        clean["InvoiceNo"].str.upper().str.startswith("C") | clean["Quantity"].lt(0)
    )
    clean["TransactionType"] = clean["IsCancellation"].map({True: "Return/Cancel", False: "Sale"})
    clean["NetAmount"] = (clean["Quantity"] * clean["UnitPrice"]).round(2)
    clean["SaleAmount"] = clean["NetAmount"].where(clean["Quantity"].gt(0), 0).round(2)
    clean["ReturnAmount"] = (-clean["NetAmount"]).where(clean["Quantity"].lt(0), 0).round(2)

    service_codes = {
        "POST", "DOT", "M", "BANK CHARGES", "AMAZONFEE", "CRUK", "D", "S", "PADS", "C2"
    }
    clean["IsNonMerchandise"] = clean["StockCode"].str.upper().isin(service_codes)

    product_rows = []
    for stock_code, group in clean.groupby("StockCode", sort=True):
        description = most_common(group["Description"], "UNKNOWN PRODUCT")
        product_rows.append(
            {
                "StockCode": stock_code,
                "ProductDescription": description,
                "ProductGroup": product_group(description),
                "IsNonMerchandise": bool(group["IsNonMerchandise"].max()),
                "FirstTransactionDate": group["InvoiceDate"].min().date(),
                "LastTransactionDate": group["InvoiceDate"].max().date(),
            }
        )
    dim_product = pd.DataFrame(product_rows)

    dim_customer = (
        clean.groupby("CustomerID", as_index=False)
        .agg(
            PrimaryCountry=("Country", most_common),
            FirstTransactionDate=("InvoiceDate", "min"),
            LastTransactionDate=("InvoiceDate", "max"),
        )
        .sort_values("CustomerID")
    )
    dim_customer["CustomerStatus"] = dim_customer["CustomerID"].eq("UNKNOWN").map(
        {True: "Unknown", False: "Known"}
    )
    dim_customer["FirstTransactionDate"] = dim_customer["FirstTransactionDate"].dt.date
    dim_customer["LastTransactionDate"] = dim_customer["LastTransactionDate"].dt.date

    countries = sorted(clean["Country"].dropna().astype(str).unique())
    dim_country = pd.DataFrame({"CountryKey": range(1, len(countries) + 1), "Country": countries})
    country_map = dict(zip(dim_country["Country"], dim_country["CountryKey"]))
    clean["CountryKey"] = clean["Country"].map(country_map).astype(int)

    date_range = pd.date_range(clean["InvoiceDate"].min().date(), clean["InvoiceDate"].max().date(), freq="D")
    dim_date = pd.DataFrame({"Date": date_range})
    dim_date["DateKey"] = dim_date["Date"].dt.strftime("%Y%m%d").astype(int)
    dim_date["Year"] = dim_date["Date"].dt.year
    dim_date["Quarter"] = "Q" + dim_date["Date"].dt.quarter.astype(str)
    dim_date["MonthNumber"] = dim_date["Date"].dt.month
    dim_date["MonthName"] = dim_date["Date"].dt.month_name()
    dim_date["YearMonth"] = dim_date["Date"].dt.strftime("%Y-%m")
    dim_date["WeekdayNumber"] = dim_date["Date"].dt.weekday + 1
    dim_date["WeekdayName"] = dim_date["Date"].dt.day_name()
    dim_date["IsWeekend"] = dim_date["WeekdayNumber"].isin([6, 7])

    fact = clean.reset_index(drop=True).copy()
    fact.insert(0, "TransactionLineID", range(1, len(fact) + 1))
    fact = fact[
        [
            "TransactionLineID", "InvoiceNo", "StockCode", "CustomerID", "CountryKey",
            "DateKey", "InvoiceDate", "Hour", "Quantity", "UnitPrice", "NetAmount",
            "SaleAmount", "ReturnAmount", "TransactionType", "IsCancellation",
            "IsNonMerchandise",
        ]
    ]

    outputs = {
        "fact_transactions.csv": fact,
        "dim_date.csv": dim_date,
        "dim_product.csv": dim_product,
        "dim_customer.csv": dim_customer,
        "dim_country.csv": dim_country,
    }
    for filename, frame in outputs.items():
        frame.to_csv(PROCESSED_DIR / filename, index=False, encoding="utf-8-sig")

    fact.head(10000).to_csv(SAMPLE_DIR / "fact_transactions_sample.csv", index=False, encoding="utf-8-sig")
    dim_date.to_csv(SAMPLE_DIR / "dim_date.csv", index=False, encoding="utf-8-sig")
    dim_product.to_csv(SAMPLE_DIR / "dim_product.csv", index=False, encoding="utf-8-sig")
    dim_customer.to_csv(SAMPLE_DIR / "dim_customer.csv", index=False, encoding="utf-8-sig")
    dim_country.to_csv(SAMPLE_DIR / "dim_country.csv", index=False, encoding="utf-8-sig")

    stats.update(
        {
            "clean_rows": int(len(fact)),
            "rows_removed": int(raw_rows - len(fact)),
            "clean_invoices": int(fact["InvoiceNo"].nunique()),
            "clean_products": int(dim_product.shape[0]),
            "clean_customers_including_unknown": int(dim_customer.shape[0]),
            "clean_countries": int(dim_country.shape[0]),
            "sale_rows": int(fact["TransactionType"].eq("Sale").sum()),
            "return_cancel_rows": int(fact["TransactionType"].eq("Return/Cancel").sum()),
            "gross_sales_gbp": round(float(fact["SaleAmount"].sum()), 2),
            "returns_gbp": round(float(fact["ReturnAmount"].sum()), 2),
            "net_revenue_gbp": round(float(fact["NetAmount"].sum()), 2),
        }
    )
    with (PROCESSED_DIR / "quality_summary.json").open("w", encoding="utf-8") as handle:
        json.dump(stats, handle, indent=2)
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
