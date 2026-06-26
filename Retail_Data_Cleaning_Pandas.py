import pandas as pd

df = pd.read_excel("Dataset\📊 Project Retail Sales & Profit Analysis (1).xlsx")  # Dataset\📊 Project Retail Sales & Profit Analysis (1).xlsx")  

print("First 5 rows ->")
print(df.head())

print("\nInfo ->")
df.info()


print("\nShape ->" , df.shape)

print("\nNull Count ->")
print(df.isnull().sum())

print("\nNull Values of Product Base Margin ->")
print(df[df["Product Base Margin"].isnull()])

df["Product Base Margin"] = (df["Product Base Margin"].fillna(df["Product Base Margin"].mean()))

print("\nTotal Null Values of Product Base Margin after filling with Mean ->", df["Product Base Margin"].isnull().sum())

df["Order Date"] = pd.to_datetime(df["Order Date"])
print("\nCorrected Order Date Format ->", df["Order Date"].dtype)

df["Ship Date"] = pd.to_datetime(df["Ship Date"])
print("\nCorrected Ship Date Format ->", df["Ship Date"].dtype)

numeric_cols = ["Sales", "Profit", "Discount", "Order Quantity"]
print("\nData Types of Sales, Profit, Discount and Order Quantity ->")
print(df[numeric_cols].dtypes)

print("\nInfo ->")
df.info()

print("\nTotal duplicated Values ->", df.duplicated().sum())

print("\nTotal Region Value Count ->")
print(df["Region"].value_counts())

print("\nTotal Product Category Value Count ->")
print(df["Product Category"].value_counts())

print("\nTotal Ship Mode Value Count ->")
print(df["Ship Mode"].value_counts())

print("\nTotal Rows and Columns ->", df.shape)

df.to_excel("Retail_Sales_Cleaned.xlsx", index=False)

print("\nRetail_Sales_Cleaned.xlsx saved successfully!")