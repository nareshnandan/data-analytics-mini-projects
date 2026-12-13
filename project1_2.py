import numpy as np
import pandas as pd

# 1. Pandas: Load the 30 students CSV file
df = pd.read_csv('students_marks.csv')

# 2. NumPy: Extract marks columns into a 2D array & calculate row-wise (axis=1) stats
marks_array = df[['Maths', 'Science', 'English']].to_numpy()
total_marks = np.sum(marks_array, axis=1)
avg_marks = np.round(np.mean(marks_array, axis=1), 2)
result_status = np.where(avg_marks >= 40, 'Pass', 'Fail')

# 3. Core Python: Custom function for Grade assignment
def assign_grade(avg):
    if avg >= 85:
        return 'A'
    elif avg >= 60:
        return 'B'
    elif avg >= 40:
        return 'C'
    else:
        return 'F'

# 4. Pandas: Add calculated columns to DataFrame
df['Total'] = total_marks
df['Average'] = avg_marks
df['Result'] = result_status
df['Grade'] = df['Average'].apply(assign_grade)

# 5. Pandas + Core Python: Sort by Total (Highest first) & add Rank (1 to 30)
final_report = df.sort_values(by='Total', ascending=False).reset_index(drop=True)
final_report.insert(0, 'Rank', range(1, len(final_report) + 1))

# 6. Core Python + NumPy: Print Class Summary & Top 10 Students
pass_count = np.sum(result_status == 'Pass')
fail_count = np.sum(result_status == 'Fail')

print(f"Total Students: {len(final_report)} | Passed: {pass_count} | Failed: {fail_count}")
print(f"Class Highest Total: {np.max(total_marks)} | Class Average: {np.round(np.mean(avg_marks), 2)}")
print("\n--- Top 10 Rankers ---")
print(final_report.head(10))

# 7. Pandas: Save the complete 30-student report to a new CSV file
final_report.to_csv('final_student_report.csv', index=False)
print("\nSaved complete report to 'final_student_report.csv'!")








