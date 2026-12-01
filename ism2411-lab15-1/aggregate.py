import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Exercise 1
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(region_rev["region"], region_rev["revenue"], color="lightblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = region_rev.iloc[0]
print(f"Q1 Top Region: {top_region['region']} with ${top_region['revenue']:,.2f}")
# Exercise 2
df["month"] = df["order_date"].dt.month
q2_df = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(9, 5))
plt.plot(q2_df["month"], q2_df["revenue"], marker="o", color="darkgreen")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_row = q2_df.loc[q2_df["revenue"].idxmax()]
peak_month = int(peak_row["month"])
avg_monthly_rev = q2_df["revenue"].mean()
pct_above_avg = ((peak_row["revenue"] - avg_monthly_rev) / avg_monthly_rev) * 100
print(f"Q2 Summary: Month {peak_month} is the peak month, generating {pct_above_avg:.1f}% above the monthly average.")


# Exercise 3
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="coral", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
print(f"Q3 Summary: Mean order size = ${mean_order:,.2f}, Median order size = ${median_order:,.2f}")
# The mean is higher than the median, the distribution is right skewed,a business analyst should use the median as an accurate measure.


# Exercise 4
# A bar chart is ideal for comparing totals by category side by side.
q4_df = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(q4_df["product_category"], q4_df["revenue"], color="slateblue")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# Exercise 5
plt.figure(figsize=(8, 5))
sns.barplot(data=region_rev, x="region", y="revenue", palette="Blues_d", hue="region", legend=False)
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

#Seaborn automatically creates a clean visual and color palettes with minimal styling code.

#Exercise 6
agg_df = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()

agg_df["avg_order_value"] = agg_df["total_revenue"] / agg_df["order_count"]
print("\nExercise 6 Aggregations:")
print(agg_df)

most_orders_region = agg_df.loc[agg_df["order_count"].idxmax(), "region"]
highest_aov_region = agg_df.loc[agg_df["avg_order_value"].idxmax(), "region"]

# North
# South


# Self Assesment
# 1. Yes, each chart has a clear title,axes, and visual data is obvious.
# 2. Contextual findings:
#    - Q1: South had $596,255.96 in revenue, which is 28.3% above the regional average.
#    - Q2: Month 12 drove $572,000.00 in revenue, which is 25.6% above the monthly average.
#    - Q3: The median order size is $114, whereas the mean is $409.20.
# 3. Where to put the clean_sales.csv file and  all the 'plt' can get confusing.