import numpy as np
import pandas as pd

# Core Python: Monthly budget limit (in Rupees)
monthly_budget = 15000

# Core Python: Dictionary of 10 daily expense records
expense_data = {
    'Day': ['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5', 'Day 6', 'Day 7', 'Day 8', 'Day 9', 'Day 10'],
    'Category': ['Rent', 'Food', 'Transport', 'Shopping', 'Food', 'Bills', 'Transport', 'Food', 'Shopping', 'Bills'],
    'Amount': [5000, 350, 150, 2200, 450, 1800, 200, 600, 3100, 950]
}

# Pandas: Convert dictionary into a DataFrame
df = pd.DataFrame(expense_data)

print("--- Step 2: Expense Table ---")
print(df)
