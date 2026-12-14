import os
import sqlite3
import pandas as pd

DB_PATH = os.path.join("data", "hr_management.db")
CSV_PATH = os.path.join("data", "employee_hr_data.csv")

class HRDatabase:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self._init_db()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    Employee_ID TEXT PRIMARY KEY,
                    Full_Name TEXT NOT NULL,
                    Email TEXT NOT NULL,
                    Gender TEXT,
                    Age INTEGER,
                    Education TEXT,
                    Department TEXT NOT NULL,
                    Designation TEXT NOT NULL,
                    Work_Location TEXT,
                    Join_Date TEXT,
                    Tenure_Years REAL,
                    Monthly_Salary_INR REAL NOT NULL,
                    Performance_Rating INTEGER,
                    Overtime TEXT,
                    Employment_Status TEXT DEFAULT 'Active'
                )
            """)
            cur = conn.execute("SELECT COUNT(*) FROM employees")
            if cur.fetchone()[0] == 0 and os.path.exists(CSV_PATH):
                df = pd.read_csv(CSV_PATH)
                df.to_sql("employees", conn, if_exists="replace", index=False)

    def fetch_all(self, search_term="", dept_filter="All"):
        query = "SELECT * FROM employees WHERE 1=1"
        params = []
        if search_term:
            query += " AND (Employee_ID LIKE ? OR Full_Name LIKE ? OR Designation LIKE ?)"
            like = f"%{search_term}%"
            params.extend([like, like, like])
        if dept_filter and dept_filter != "All":
            query += " AND Department = ?"
            params.append(dept_filter)
        query += " ORDER BY Employee_ID DESC"
        with self._connect() as conn:
            return pd.read_sql_query(query, conn, params=params)

    def add_employee(self, record: tuple):
        with self._connect() as conn:
            conn.execute("""
                INSERT INTO employees VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, record)

    def update_employee(self, emp_id: str, name: str, dept: str, role: str, location: str, salary: float, rating: int, status: str):
        with self._connect() as conn:
            conn.execute("""
                UPDATE employees
                SET Full_Name=?, Department=?, Designation=?, Work_Location=?,
                    Monthly_Salary_INR=?, Performance_Rating=?, Employment_Status=?
                WHERE Employee_ID=?
            """, (name, dept, role, location, salary, rating, status, emp_id))

    def delete_employee(self, emp_id: str):
        with self._connect() as conn:
            conn.execute("DELETE FROM employees WHERE Employee_ID=?", (emp_id,))

    def get_kpis(self):
        df = self.fetch_all()
        total = len(df)
        active = int((df["Employment_Status"] == "Active").sum())
        resigned = int((df["Employment_Status"] == "Resigned").sum())
        attrition = (resigned / total * 100) if total else 0.0
        payroll = df[df["Employment_Status"] == "Active"]["Monthly_Salary_INR"].sum()
        avg_sal = df["Monthly_Salary_INR"].mean() if total else 0.0
        return {
            "total": total,
            "active": active,
            "resigned": resigned,
            "attrition": attrition,
            "payroll": payroll,
            "avg_sal": avg_sal
        }
