import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.month  
df.info()


print("---Exercise 1---")

by_region = (df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False))
print(by_region)
# ==========================================
# Exercise 1 (Seaborn version for Exercise 5)
# Business question: Which region creates the most revenue?
# ==========================================
plt.figure(figsize=(8, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#2E86AB")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

# South is the top region with $610,185.68 in revenue.

print("---Exercise 2---")

monthly = df.groupby("month")["revenue"].sum()
# ==========================================
# Exercise 2
# Business question: How does revenue change month to month, and when does it peak?
# ==========================================
plt.plot(monthly.index, monthly.values, marker="o")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()

# December is the peak month with revenue 25.9% higher than the average monthly revenue.

print("---Exercise 3---")
# ==========================================
# Exercise 3
# Business question: What does a typical order size look like?
# ==========================================
plt.hist(df["revenue"], bins=20)
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()
print("Median:", df["revenue"].median())
print("Mean:", df["revenue"].mean())

# The graph is skewed to the right because the mean is much greater than the median. I think for a business analyst they would want to focus on the median because it is less affected by outliers. 

print("---Exercise 4---")
# ==========================================
# Exercise 4
# Business question: What is the average order size by month?
# ==========================================
avg_by_month = df.groupby("month")["revenue"].mean()
plt.bar(avg_by_month.index, avg_by_month.values)
plt.xticks(range(1, 13))
plt.title("Average Order Size by Month")
plt.xlabel("Month")
plt.ylabel("Average Order Revenue ($)")
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()
print(avg_by_month)

# December has the lowest average order size, so its revenue peak must just come from more orders.
# April has the highest average order size.

print("---Exercise 5---")
import seaborn as sns
by_region = df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False)
print(by_region)

sns.barplot(data=by_region, x="region", y="revenue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Seaborn takes the DataFrame and column names directly, so I don't have to do it myself like with plt.bar. It also adds colors automatically.

print("---Exercise 6---")

by_region_agg = df.groupby("region").agg({"revenue": "sum", "order_id": "count"})
print(by_region_agg)
aov = by_region_agg["revenue"] / by_region_agg["order_id"]
print(aov)

# South has the most orders at 1,465.
# North has the highest average order value at $459.07.

