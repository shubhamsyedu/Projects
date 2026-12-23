Summary:
- Product performance
- Customer analysis
- Shipping analysis
- Returns and profitability


Dashboard Link: https://public.tableau.com/app/profile/shubham.syedu/viz/Superstore-Sales-Analysis-Tableau-Dashboard_17980127223220/Dashboard1?publish=yes

This project aims to create a holistic, multi-page Tableau dashboard for a deep-dive analysis of the Superstore sales data. The goal is to provide stakeholders with a comprehensive and interactive tool to monitor performance, identify trends, and make data-driven decisions. The dashboard is segmented into five key areas: a general Overview, and detailed dashboards for Product, Customer, Shipping, and Returns analysis.

Steps Followed
Step 1: Data Connection and Modeling

Connected to three distinct CSV files in Tableau: Orders, Returns, and Users.
In the Data Source page, relationships (joins) were established between the tables. A key relationship was created between the Orders and Returns tables using Order ID to analyze returned sales.
Step 2: Calculated Fields

Created several Calculated Fields to compute essential KPIs for each section of the dashboard.
Key calculations include: Total Sales, Total Profit, Count of Orders, Count of Returns, Return Rate %, and Average Shipping Days.
Step 3: Dashboard Design and Navigation

Designed a cohesive five-dashboard story with a consistent theme and clear navigation actions.
Implemented interactive Filters on the overview dashboard for Region, State, and Category to allow users to filter the entire workbook dynamically.
Step 4: Worksheet and Dashboard Creation

Overview Dashboard: Created high-level KPI text boxes, pie charts for "Sales by Category" and "Sales by Segment," and a dual-axis chart for "Sales and Profit over time."
Product Dashboard: Built bar charts for "Sales by Sub-Category" and "Profit by Sub-Category," a scatter plot to analyze "Sales vs. Profit by Product," and a detailed product text table.
Customer Dashboard: Designed a map for "Sales by State," a bar chart for the "Top 10 Customers by Sales," and a detailed customer table.
Shipping Dashboard: Added KPI text boxes for shipping metrics, a pie chart for "Sales by Ship Mode," and charts analyzing shipping costs.
Returns Dashboard: Included KPI text boxes for "Return Rate" and "Total Returned Sales," with bar charts breaking down "Returns by Category" and "Sub-Category."
Step 5: Publishing

The final, interactive dashboard was published to Tableau Public (or Tableau Server) for accessibility and sharing.
