# DAX Measures

The report keeps business calculations in a dedicated `_Measures` table. The core calculations below separate gross activity, valid net sales, and customer-specific analysis.

## Sales and returns

```DAX
Gross Sales =
CALCULATE (
    SUM ( fact_Transactions[LineAmount] ),
    fact_Transactions[IncludeInGrossSales] = TRUE ()
)
```

```DAX
Net Sales =
CALCULATE (
    SUM ( fact_Transactions[LineAmount] ),
    fact_Transactions[IncludeInNetSales] = TRUE ()
)
```

```DAX
Return Value =
[Gross Sales] - [Net Sales]
```

```DAX
Return Rate =
DIVIDE ( [Return Value], [Gross Sales] )
```

## Orders

```DAX
Gross Orders =
CALCULATE (
    DISTINCTCOUNT ( fact_Transactions[InvoiceNo] ),
    fact_Transactions[IncludeInGrossSales] = TRUE ()
)
```

```DAX
Average Order Value =
DIVIDE ( [Gross Sales], [Gross Orders] )
```

## Customer analysis

```DAX
Known Customers =
CALCULATE (
    DISTINCTCOUNT ( fact_Transactions[CustomerID] ),
    fact_Transactions[IncludeInCustomerAnalysis] = TRUE ()
)
```

```DAX
Customer Net Sales =
CALCULATE (
    [Net Sales],
    fact_Transactions[IncludeInCustomerAnalysis] = TRUE ()
)
```

```DAX
Customer Sales Share =
DIVIDE ( [Customer Net Sales], [Net Sales] )
```

```DAX
Average Sales per Customer =
DIVIDE ( [Customer Net Sales], [Known Customers] )
```

`Repeat Customers` counts identified customers with more than one qualifying order. `Repeat Customer Rate` divides repeat customers by known customers.

## Formatting

- Sales and return values: GBP currency
- Order and customer counts: whole number with thousands separator
- Return rate, customer sales share, and repeat customer rate: percentage
- Average order value and average sales per customer: GBP currency
