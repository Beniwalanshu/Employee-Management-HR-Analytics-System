# Employee Management & HR Analytics System

Desktop **Python (Tkinter) + SQL (SQLite / MySQL)** HR Management application combined with an **HR Workforce & Attrition Analytics** suite tracking **320 employees**, **₹283.30 Lakhs active monthly payroll**, departmental compensation, and attrition drivers.

---

## Executive HR Metrics & Insights

| Metric | Value | Key HR Insight |
| :--- | :--- | :--- |
| **Total Workforce Records** | **320 Employees** | Across 6 corporate departments & 6 Indian metro hubs |
| **Active vs. Resigned** | **269 Active / 51 Resigned** | Overall attrition rate stands at **15.94%** |
| **Active Monthly Payroll** | **₹28,329,900 (₹283.30 L)** | Engineering & IT accounts for the largest payroll share |
| **Average Monthly Salary** | **₹104,628** | Scales with tenure and technical specialization |
| **Overtime Attrition Driver** | **23.7% (OT) vs 12.6% (Non-OT)** | Overtime staff show more than 2x higher turnover risk |

---

## Visual HR & Payroll Analytics

### 1. Departmental Monthly Payroll & Headcount
![Department Payroll Headcount](images/department_payroll_headcount.png)

### 2. Attrition Rate & Overtime Impact Analysis
![Attrition and Overtime Analysis](images/attrition_and_overtime_analysis.png)

### 3. Compensation Benchmark by Work Location
![Salary by Work Location](images/salary_by_work_location.png)

### 4. Performance Ratings & Workforce Tenure Mix
![Performance and Tenure Mix](images/performance_and_tenure_mix.png)

---

## Core Application Features (`app.py`)

* **Full CRUD Employee Management:** Add new hires, update salaries/designations/status, delete records, and live-search across Employee ID, Name, or Department.
* **Live Executive KPI Cards:** Automatically recalculates Total Headcount, Active Staff, Attrition Rate %, Active Monthly Payroll, and Avg Salary on every database update.
* **Built-in Department Analytics Window:** One-click departmental summary table inside the Tkinter GUI.
* **Dual SQL Architecture:** Works zero-config out of the box with SQLite (`data/hr_management.db`) and includes a complete MySQL 8.0 schema & queries (`sql/mysql_hr_schema_and_queries.sql`).

---

## Project Structure

```text
Employee-Management-HR-Analytics-System/
├── analytics/
│   └── hr_analytics_report.py               # CLI HR & attrition analytics script
├── data/
│   ├── employee_hr_data.csv                 # 320 employee records dataset
│   └── hr_management.db                     # Pre-populated SQLite database for GUI
├── images/
│   ├── department_payroll_headcount.png     # Department payroll & headcount chart
│   ├── attrition_and_overtime_analysis.png  # Attrition & overtime impact visualization
│   ├── salary_by_work_location.png          # City-wise average compensation chart
│   └── performance_and_tenure_mix.png       # Performance rating & tenure breakdown
├── sql/
│   └── mysql_hr_schema_and_queries.sql      # MySQL table DDL & analytical SQL queries
├── app.py                                   # Tkinter desktop GUI application
├── database.py                              # Modular SQLite/SQL database handler
└── README.md                                # Project documentation & visual insights
```

---

## How to Run Locally

1. **Launch the Tkinter Desktop App:**
   ```bash
   python app.py
   ```
2. **Run the Command-Line HR Analytics Report:**
   ```bash
   python analytics/hr_analytics_report.py
   ```
3. **Run MySQL Queries (Optional):**
   Execute `sql/mysql_hr_schema_and_queries.sql` in MySQL Workbench and import `data/employee_hr_data.csv`.
