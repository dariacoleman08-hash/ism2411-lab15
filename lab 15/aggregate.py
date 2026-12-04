#Reflection Question 1:
#Clear titles and labels make my charts easy to understand.

#Reflection Question 2:
#See the numerical findings below each chart.

#Reflection Question 3:
#Choosing the right chart was the hardest part.
#I now understand how charts communicate business results.

#AI Use Disclosure:
#I used ChatGPT for coding, debugging, and reflection assistance.


#  Exercise 1: Revenue by Region
# Which region generates the most revenue?
# Exercise 2: Monthly Revenue Trend
# Which month generates the most revenue?
# Exercise 3: Order Size Distribution
# What is the typical order size?
# Exercise 4: Custom Business Question
# Which product category generates the most revenue?



import pandas as pd
import matplotlib.pyplot as plt
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# Exercise 1: Revenue by Region

# Which region generates the most revenue?
print("\nExercise 1: Revenue by Region")

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

print(region_revenue)

plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = region_revenue.iloc[0]

print(f"The top region is {top_region['region']} with ${top_region['revenue']:,.2f} in revenue.")

# South generated the most revenue at $605, 454.95.

# Exercise 2: Monthly Revenue Trend

# Which month generates the most revenue?
print("\nExercise 2: Monthly Revenue Trend")

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

print(monthly_revenue)

plt.figure(figsize=(8, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="green")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly_revenue.idxmax()
average = monthly_revenue.mean()
percent_above = ((monthly_revenue.max() - average) / average) * 100

print(f"Month {peak_month} had the highest revenue, {percent_above:.2f}% above average.")

# December had the highest revenue, 26.48% above average.

# Exercise 3: Order Size Distribution

# What is the typical order size?
print("\nExercise 3: Order Size Distribution")

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="orange", edgecolor="black")

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean Order Size: ${mean_order:.2f}")
print(f"Median Order Size: ${median_order:.2f}")

if df["revenue"].skew() > 0.5:
    print("The distribution is right-skewed, so the median better represents a typical order.")
elif df["revenue"].skew() < -0.5:
    print("The distribution is left-skewed, so the median is more representative.")
else:
    print("The distribution is approximately symmetric, so the mean is representative.")

# The mean was $409.32 and the median was $144.99.
# This suggets a right-skewed distribution, so the median better represents a typical order.

# Exercise 4: Custom Business Question

# Which product category generates the most revenue?
print("\nExercise 4: Revenue by Product Category")

category_revenue = df.groupby("product_category")["revenue"].sum()
category_revenue = category_revenue.sort_values(ascending=False)

print(category_revenue)

# A bar chart makes it easy to compare revenue across categories.
plt.figure(figsize=(8, 5))
plt.bar(category_revenue.index, category_revenue.values, color="purple")
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print("Top category:", category_revenue.idxmax())

# Exercise 5: Seaborn Version

import seaborn as sns

print("\nExercise 5: Seaborn Version")

plt.figure(figsize=(8, 5))

sns.barplot(data=region_revenue, x="region", y="revenue", color="teal")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Seaborn allows me to use DataFrame column names
# directly, making the plotting code simpler.
print("Seaborn chart saved successfully!")

# Exercise 6: Multiple Aggregations

print("\nExercise 6: Multiple Aggregations")

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
).round(2)

print(region_summary)

print("Region with most orders:", region_summary["order_count"].idxmax())

print("Region with highest average order value:", region_summary["average_order_value"].idxmax())

# South had the most orders with 1,465.
# North had the highest average order value.