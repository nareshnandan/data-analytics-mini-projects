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

print("--- Expense Table ---")
print(df)

# NumPy: Extract the 'Amount' column as a 1D NumPy array
amounts = df['Amount'].to_numpy()

# NumPy: Basic aggregations
total_spent = np.sum(amounts)
highest_spent = np.max(amounts)
average_spent = np.round(np.mean(amounts), 2)

# NumPy: Vectorized calculation for percentage of total spending
share_percent = np.round((amounts / total_spent) * 100, 2)

# NumPy: Flag expenses above ₹1000 as 'High' and others as 'Normal'
expense_tag = np.where(amounts > 1000, 'High', 'Normal')

# 4. Pandas: Update DataFrame, filter high expenses & summarize by category
df['Share (%)'] = share_percent
df['Level'] = expense_tag

high_expenses = df[df['Level'] == 'High']
category_summary = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)

# 5. Core Python: Budget check & final report output
remaining_budget = monthly_budget - total_spent

print("--- Updated Expense Table ---")
print(df)

print("\n--- High Expenses (> ₹1000) ---")
print(high_expenses)

print("\n--- Category-Wise Total Spending ---")
print(category_summary)

print("\n--- Budget Summary ---")
print(f"Monthly Budget : {monthly_budget}")
print(f"Total Spent    : {total_spent}")
print(f"Average / Day  : {average_spent}")

if remaining_budget >= 0:
    print(f"Status         : Within Budget! (₹{remaining_budget} remaining)")
else:
    print(f"Status         : Over Budget by ₹{abs(remaining_budget)}!")

