import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\Shreesh Poojary\Shree Code\Projects\Data Analytics\E-Commerce\ecommerce_sales_analytics_5000.csv", engine='python',on_bad_lines='skip')
missing_values = df.isnull().sum()

print(missing_values)
df["order_date"] = pd.to_datetime(df["order_date"],errors='coerce')
df = df.dropna(subset=["order_id"])

df["order_month"] = df["order_date"].dt.month
print(df[df["order_month"]>0])