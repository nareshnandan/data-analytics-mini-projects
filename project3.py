import numpy as np
import pandas as pd

# Pandas: Load the messy CSV file
df = pd.read_csv('raw_employees.csv')

# Core Python + Pandas: Initial data health report
print("--- Dirty Data Check ---")
print(f"Total Rows Loaded : {len(df)}")
print(f"Duplicate Rows    : {df.duplicated().sum()}")
print("\nMissing Values per Column:")
print(df.isnull().sum())
