import numpy as np
import pandas as pd

# 1. Sample Dataset Creation
np.random.seed(42)
n = 200

data = {
    "Order_ID": range(1001, 1001 + n),
    "Category": np.random.choice(["Electronics", "Clothing", "Home", "Books"], size=n),
    "Region": np.random.choice(["North", "South", "East", "West"], size=n),
    "Price": np.random.normal(loc=1500, scale=400, size=n).round(2),
    "Quantity": np.random.randint(1, 6, size=n),
    "Rating": np.random.choice([1, 2, 3, 4, 5, np.nan], size=n, p=[0.05, 0.1, 0.15, 0.3, 0.35, 0.05])
}

df = pd.DataFrame(data)

# Add intentional anomalies for EDA detection
df.loc[5, "Price"] = -250.0     # Invalid negative price
df.loc[12, "Price"] = 25000.0   # Extreme outlier
df.loc[20, "Region"] = None     # Missing value

df["Total_Sales"] = df["Price"] * df["Quantity"]
df.to_csv("sales_data.csv", index=False)

# 2. Data Structure & Info
print("--- SHAPE (Rows, Columns) ---")
print(df.shape)

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 3. Statistical Summary
print("\n--- NUMERICAL SUMMARY ---")
print(df.describe())

# 4. Data Issues / Anomalies Check
print("\n--- NEGATIVE OR ZERO PRICES ---")
print(df[df["Price"] <= 0])

print("\n--- HIGH PRICE OUTLIERS (> 5000) ---")
print(df[df["Price"] > 5000])

# 5. Group-wise Trends & Insights
print("\n--- TOTAL SALES BY CATEGORY ---")
print(df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False))

print("\n--- AVERAGE RATING BY REGION ---")
print(df.groupby("Region")["Rating"].mean().round(2))
