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

# Pandas + Python String Methods: Remove extra spaces & standardize text casing
df['Name'] = df['Name'].str.strip().str.title()
df['Department'] = df['Department'].str.strip().str.upper()
df['City'] = df['City'].str.strip().str.title()

# Fix specific uppercase exception ('HR' stays 'HR', 'IT' stays 'IT', others Title Case)
df['Department'] = df['Department'].replace({'FINANCE': 'Finance', 'MARKETING': 'Marketing'})

# Pandas: Remove duplicate rows & reset row index
df = df.drop_duplicates(subset='EmpID', keep='first').reset_index(drop=True)

print(f"\nRows after removing duplicates: {len(df)}")

# NumPy: Calculate median Age and average Salary ignoring NaN values
median_age = int(np.nanmedian(df['Age'].to_numpy()))
mean_salary = np.round(np.nanmean(df['Salary'].to_numpy()), 0)

# Pandas: Fill missing values cleanly
df['Age'] = df['Age'].fillna(median_age).astype(int)
df['Salary'] = df['Salary'].fillna(mean_salary)
df['Department'] = df['Department'].fillna('Unassigned')

print("\n--- Missing Values After Cleaning ---")
print(df.isnull().sum())

# NumPy: Tag Salary Band based on ₹65,000 threshold
salaries = df['Salary'].to_numpy()
df['Salary_Band'] = np.where(salaries >= 65000, 'Senior', 'Junior/Mid')


