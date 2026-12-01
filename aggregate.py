import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.month  
df.info()


print("---Exercise 1---")

by_region = (df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False))
print(by_region)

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

plt.plot(monthly.index, monthly.values, marker="o")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()

# December is the peak month with revenue 25.9% higher than the average monthly revenue.