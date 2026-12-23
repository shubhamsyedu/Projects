# Alteryx-Tableau-Movie-Analytics-Project

## 📌 Overview
This project is part of the **Business Intelligence Lab** coursework.  
It demonstrates an end-to-end analytics pipeline using **Alteryx Designer** for data preparation and **Tableau** for interactive visualization.  
The dataset focuses on **movie ticket sales and revenue analysis**.

---

## 🛠️ Tools & Technologies
- **Alteryx Designer** → workflow automation, data cleaning, transformation
- **Tableau** → dashboard creation, visualization, reporting
- **Excel/CSV** → input and output datasets

---

## 📂 Project Structure

```

Dataset/                → Raw movie dataset (Excel/CSV)
Alteryx_Workflow/       → Alteryx workflow (.yxmd)
Outputs/                → Cleaned datasets (Excel/CSV/PDF)
Tableau_Dashboard/      → Tableau packaged workbook (.twbx)
README.md               → Project documentation

```

---

## 🔎 Part 1: Alteryx Designer
- Workflow file: `Movie_Analytics_Workflow.yxmd`
- Key outputs:
  - `MasterList Movie Records.xlsx`
  - `GR by Movie 20192022.xlsx`
  - `Movie Tickets Above Average.csv`
  - `Movie Revenue by Year.csv`
  - `Movie Revenue by Month.csv`
  - `Top20_Report.pdf`

---

## 📊 Part 2: Tableau Dashboard
- Dashboard file: `Movie_Analytics_Dashboard.twbx`
- Uses cleaned dataset (`MasterList Movie Records.xlsx`) from Alteryx
- Provides insights into:
  - Ticket sales trends
  - Revenue growth by year/month
  - Top movies by gross revenue

---

## ▶️ How to Run
1. Open **Alteryx Designer** → load `Movie_Analytics_Workflow.yxmd` → run workflow.
2. Check **Outputs/** folder for generated Excel/CSV/PDF files.
3. Open **Tableau** → load `Movie_Analytics_Dashboard.twbx` → connect to outputs.
4. Explore interactive charts and dashboards.

---

## 🎯 Learning Outcomes
- Practical experience in **data preparation** and **ETL workflows** using Alteryx.
- Building **business intelligence dashboards** in Tableau.
- Understanding how raw datasets are transformed into actionable insights.
