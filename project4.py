import numpy as np
import pandas as pd

# Pandas: Load the 36-row supermarket sales CSV
df = pd.read_csv('supermarket_sales.csv')
print("--- Dataset Overview ---")
print(f"Total Orders : {df.shape[0]} | Total Columns : {df.shape[1]}")

# 2. Core Python + Pandas: Map category discount rates using a dictionary
discount_rules = {
    'Electronics': 0.10,
    'Clothing': 0.15,
    'Home Decor': 0.08,
    'Groceries': 0.05
}
df['Discount_Rate'] = df['Category'].map(discount_rules)

# 3. NumPy: Vectorized Gross Sales, Discount, GST (18%), and Net Revenue
qty = df['Quantity'].to_numpy()
price = df['Unit_Price'].to_numpy()
disc_rate = df['Discount_Rate'].to_numpy()

