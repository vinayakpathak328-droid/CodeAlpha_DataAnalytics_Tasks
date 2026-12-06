import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")

df = pd.read_csv("sales_data.csv")
clean_df = df[(df["Price"] > 0) & (df["Price"] < 10000)].dropna(subset=["Region"])

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("CodeAlpha Task 3: Sales & Customer Insights Dashboard", fontsize=16, fontweight="bold")

# Chart 1: Category-wise Total Sales
cat_sales = clean_df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False)
sns.barplot(x=cat_sales.index, y=cat_sales.values, ax=axes[0, 0], palette="viridis")
axes[0, 0].set_title("Total Sales by Category")
axes[0, 0].set_ylabel("Total Sales")

# Chart 2: Region-wise Sales Distribution
sns.boxplot(x="Region", y="Total_Sales", data=clean_df, ax=axes[0, 1], palette="Set2")
axes[0, 1].set_title("Order Value Spread by Region")
axes[0, 1].set_ylabel("Total Sales")

# Chart 3: Price Distribution
sns.histplot(clean_df["Price"], bins=20, kde=True, ax=axes[1, 0], color="teal")
axes[1, 0].set_title("Product Price Distribution")
axes[1, 0].set_xlabel("Price")

# Chart 4: Average Rating by Category
avg_rating = clean_df.groupby("Category")["Rating"].mean().sort_values(ascending=False)
sns.barplot(x=avg_rating.index, y=avg_rating.values, ax=axes[1, 1], palette="magma")
axes[1, 1].set_title("Average Rating by Category")
axes[1, 1].set_ylabel("Average Rating (out of 5)")
axes[1, 1].set_ylim(0, 5)

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig("sales_dashboard.png", dpi=300)
plt.show()
