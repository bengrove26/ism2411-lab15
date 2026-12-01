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
