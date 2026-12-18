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

# Core Python: Custom function to calculate Annual Bonus by Department
def calculate_bonus(row):
    if row['Department'] in ['IT', 'Finance']:
        return round(row['Salary'] * 0.12, 2)
    else:
        return round(row['Salary'] * 0.10, 2)

# Pandas: Apply function row-wise (axis=1) & compute Total Compensation
df['Annual_Bonus'] = df.apply(calculate_bonus, axis=1)
df['Total_Package'] = df['Salary'] + df['Annual_Bonus']

# Pandas: Group by Department for HR summary
dept_summary = (
    df.groupby('Department', as_index=False)
    .agg(
        Employees=('EmpID', 'count'),
        Avg_Age=('Age', 'mean'),
        Avg_Salary=('Salary', 'mean'),
        Total_Payroll=('Total_Package', 'sum')
    )
    .sort_values(by='Total_Payroll', ascending=False)
)

dept_summary['Avg_Age'] = np.round(dept_summary['Avg_Age'], 1)
dept_summary['Avg_Salary'] = np.round(dept_summary['Avg_Salary'], 2)

print("\n--- Final Cleaned Employee Table ---")
print(df.to_string(index=False))

print("\n--- Department HR Summary ---")
print(dept_summary.to_string(index=False))

# Pandas: Save cleaned dataset and summary report
df.to_csv('cleaned_employees.csv', index=False)
dept_summary.to_csv('department_hr_summary.csv', index=False)
print("\nSaved 'cleaned_employees.csv' and 'department_hr_summary.csv' successfully!")
