import pandas as pd

df = pd.read_excel("Retail_Sales_Cleaned.xlsx")

print("Dataset Loaded Successfully!")

# Total Sales
print("\nTotal Sales ->", df["Sales"].sum())

# Total Profit
print("\nTotal Profit ->", df["Profit"].sum())

# Average Discount
print("\nAverage Discount ->", df["Discount"].mean())

# Top 5 Region by Sales
print("\nTop 5 Region by Sales ->")
sales_region = (
    df.groupby("Region", as_index=False)
    .agg(Total_Sales=("Sales", "sum"))
    .sort_values("Total_Sales", ascending=False)
    .reset_index(drop=True).head(5)
)
print(sales_region)

# Most Profitable Product Category
print("\nMost Profitable Product Category ->")
print(
    df.groupby("Product Category", as_index=False)
    .agg(Total_Profit=("Profit", "sum"))
    .sort_values("Total_Profit", ascending=False)
    .reset_index(drop=True).head(1)
)

# Sales by Ship Mode
print("\nSales by Ship Mode ->")
ship_mode = (
    df.groupby("Ship Mode", as_index=False)
    .agg(Total_Sales=("Sales", "sum"))
    .sort_values("Total_Sales", ascending=False)
    .reset_index(drop=True)
)
print(ship_mode)

# Top 10 Products by Sales
print("\nTop 10 Products by Sales ->")
top_products = (
    df.groupby("Product Name", as_index=False)
    .agg(Total_Sales=("Sales", "sum"))
    .sort_values("Total_Sales", ascending=False)
    .head(10).reset_index(drop=True)
)
print(top_products)

# Orders by Region
print("\nOrders by Region ->")
print(
    df.groupby("Region", as_index=False)
    .agg(Total_Orders=("Order ID", "count"))
    .sort_values("Total_Orders", ascending=False)
    .reset_index(drop=True)
)

# Sales by Order Priority
print("\nSales by Order Priority ->")
order_priority = (
    df.groupby("Order Priority", as_index=False)
    .agg(Total_Sales=("Sales", "sum"))
    .sort_values("Total_Sales", ascending=False)
    .reset_index(drop=True)
)
print(order_priority)

# Profit by Customer Segment
print("\nProfit by Customer Segment ->")
profit_segment = (
    df.groupby("Customer Segment", as_index=False)
    .agg(Total_Profit=("Profit", "sum"))
    .sort_values("Total_Profit", ascending=False)
    .reset_index(drop=True)
)
print(profit_segment)

# Monthly Sales Trend
print("\nMonthly Sales Trend ->")
df["Order Month"] = df["Order Date"].dt.month
monthly_sales = df.groupby("Order Month", as_index=False).agg(
    Total_Sales=("Sales", "sum")
)
print(monthly_sales)
