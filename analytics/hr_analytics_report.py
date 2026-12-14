import os
import pandas as pd

df = pd.read_csv("data/employee_hr_data.csv")

print("=== WORKFORCE & PAYROLL EXECUTIVE SUMMARY ===")
total_emp = len(df)
active_df = df[df["Employment_Status"] == "Active"]
resigned_df = df[df["Employment_Status"] == "Resigned"]
attrition_rate = (len(resigned_df) / total_emp) * 100

print(f"Total Employees      : {total_emp}")
print(f"Active Workforce     : {len(active_df)}")
print(f"Resigned Employees   : {len(resigned_df)} ({attrition_rate:.2f}% Attrition)")
print(f"Active Monthly Payroll: ₹{active_df['Monthly_Salary_INR'].sum():,.2f}")
print(f"Average Salary (All) : ₹{df['Monthly_Salary_INR'].mean():,.2f}")

print("\n=== DEPARTMENTAL PAYROLL & ATTRITION ===")
dept_summary = df.groupby("Department").agg(
    Headcount=("Employee_ID", "count"),
    Active_Count=("Employment_Status", lambda s: (s == "Active").sum()),
    Avg_Salary_INR=("Monthly_Salary_INR", "mean"),
    Total_Payroll_INR=("Monthly_Salary_INR", "sum"),
    Attrition_Pct=("Employment_Status", lambda s: (s == "Resigned").mean() * 100),
    Avg_Rating=("Performance_Rating", "mean")
).sort_values("Total_Payroll_INR", ascending=False)
print(dept_summary.round(2))

print("\n=== OVERTIME IMPACT ON ATTRITION ===")
ot_summary = df.groupby("Overtime").agg(
    Employees=("Employee_ID", "count"),
    Attrition_Rate_Pct=("Employment_Status", lambda s: (s == "Resigned").mean() * 100)
)
print(ot_summary.round(2))

os.makedirs("data", exist_ok=True)
dept_summary.reset_index().to_csv("data/department_hr_summary.csv", index=False)
print("\nSaved department summary to data/department_hr_summary.csv")
