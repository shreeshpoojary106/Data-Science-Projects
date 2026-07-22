import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns

sns.set_theme(style="whitegrid")

df = pd.read_csv("E-commerce\ecommerce_sales_analytics_5000.csv")

print(df.info())
print(df.head())

df['order_date'] = pd.to_datetime(df['order_date'])

df['month_year'] = df['order_date'].dt.to_period('M')

missing_data = df.isnull().sum()
print("Missing Values:\n", missing_data)

plt.figure(figsize=(10, 6))
cat_revenue = df.groupby('product_category')['revenue'].sum().sort_values(ascending=False)

sns.barplot(x=cat_revenue.index, y=cat_revenue.values, palette='viridis')
plt.title('Total Revenue by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 6))
region_revenue = df.groupby('region')['revenue'].sum().sort_values(ascending=False)

sns.barplot(x=region_revenue.index, y=region_revenue.values, palette='magma')
plt.title('Total Revenue by Region')
plt.xlabel('Region')
plt.ylabel('Total Revenue ($)')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 6))
sns.boxplot(x='delivery_days', y='customer_rating', data=df, palette='coolwarm')

plt.title('Impact of Delivery Days on Customer Rating')
plt.xlabel('Delivery Days')
plt.ylabel('Customer Rating')
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 6))
monthly_trend = df.resample('ME', on='order_date')['revenue'].sum().reset_index()
monthly_trend['rolling_avg'] = monthly_trend['revenue'].rolling(window=3, center=True).mean()

sns.lineplot(
    x='order_date', 
    y='revenue', 
    data=monthly_trend, 
    marker='o', 
    color='skyblue', 
    label='Raw Monthly Revenue', 
    alpha=0.8
)

sns.lineplot(
    x='order_date', 
    y='rolling_avg', 
    data=monthly_trend, 
    color='darkblue', 
    linewidth=2.5, 
    label='3-Month Moving Average'
)

plt.title('Monthly Revenue Trend', fontsize=16, fontweight='bold')
plt.xlabel('Date', fontsize=12)
plt.ylabel('Total Revenue ($)', fontsize=12)

ax = plt.gca()
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=6))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
plt.xticks(rotation=45)

plt.legend()
plt.tight_layout()
plt.show()