import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from database import HRDatabase

class HRManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Management & HR Analytics System")
        self.root.geometry("1220x720")
        self.root.configure(bg="#F1F5F9")
        self.db = HRDatabase()

        self._setup_styles()
        self._build_header()
        self._build_kpi_bar()
        self._build_main_workspace()
        self.refresh_table()

    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#FFFFFF", foreground="#0F172A", rowheight=28, fieldbackground="#FFFFFF", font=("Segoe UI", 9))
        style.configure("Treeview.Heading", background="#0F4C81", foreground="#FFFFFF", font=("Segoe UI", 9, "bold"))
        style.map("Treeview", background=[("selected", "#0284C7")])

    def _build_header(self):
        hdr = tk.Frame(self.root, bg="#0F4C81", height=58)
        hdr.pack(fill="x")
        tk.Label(hdr, text="EMPLOYEE MANAGEMENT & HR ANALYTICS SYSTEM", bg="#0F4C81", fg="white",
                 font=("Segoe UI", 14, "bold")).pack(side="left", padx=20, pady=14)
        tk.Button(hdr, text="View Dept Analytics", bg="#06B6D4", fg="#0F172A", font=("Segoe UI", 9, "bold"),
                  relief="flat", padx=14, pady=5, cursor="hand2", command=self.show_analytics_popup).pack(side="right", padx=20, pady=12)

    def _build_kpi_bar(self):
        self.kpi_frame = tk.Frame(self.root, bg="#F1F5F9")
        self.kpi_frame.pack(fill="x", padx=16, pady=(12, 6))
        self.kpi_vars = {}
        cards = [
            ("Total Headcount", "total", "#0F4C81"),
            ("Active Employees", "active", "#0284C7"),
            ("Attrition Rate", "attrition", "#DC2626"),
            ("Active Monthly Payroll", "payroll", "#0F4C81"),
            ("Avg Monthly Salary", "avg_sal", "#0284C7")
        ]
        for idx, (title, key, color) in enumerate(cards):
            card = tk.Frame(self.kpi_frame, bg="white", bd=1, relief="solid", highlightbackground="#CBD5E1", highlightthickness=1)
            card.grid(row=0, column=idx, padx=6, sticky="nsew")
            self.kpi_frame.columnconfigure(idx, weight=1)
            tk.Label(card, text=title, bg="white", fg="#64748B", font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=12, pady=(8, 2))
            var = tk.StringVar(value="--")
            self.kpi_vars[key] = var
            tk.Label(card, textvariable=var, bg="white", fg=color, font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=12, pady=(0, 8))

    def _build_main_workspace(self):
        main = tk.Frame(self.root, bg="#F1F5F9")
        main.pack(fill="both", expand=True, padx=16, pady=8)

        # Left Form Panel
        form = tk.LabelFrame(main, text=" Employee Record Form ", bg="white", fg="#0F4C81", font=("Segoe UI", 10, "bold"), padx=14, pady=10)
        form.pack(side="left", fill="y", padx=(0, 12))

        self.vars = {
            "emp_id": tk.StringVar(),
            "name": tk.StringVar(),
            "email": tk.StringVar(),
            "gender": tk.StringVar(value="Male"),
            "age": tk.StringVar(value="27"),
            "edu": tk.StringVar(value="Bachelor's"),
            "dept": tk.StringVar(value="Engineering & IT"),
            "role": tk.StringVar(),
            "loc": tk.StringVar(value="Bengaluru"),
            "salary": tk.StringVar(),
            "rating": tk.StringVar(value="4"),
            "overtime": tk.StringVar(value="No"),
            "status": tk.StringVar(value="Active")
        }

        fields = [
            ("Employee ID *", "emp_id", "entry"),
            ("Full Name *", "name", "entry"),
            ("Work Email *", "email", "entry"),
            ("Gender", "gender", ["Male", "Female"]),
            ("Age", "age", "entry"),
            ("Department", "dept", ["Engineering & IT", "Sales & Marketing", "Finance & Accounts", "Human Resources", "Operations & Supply", "Customer Support"]),
            ("Designation *", "role", "entry"),
            ("Location", "loc", ["Bengaluru", "Mumbai", "Delhi NCR", "Hyderabad", "Pune", "Chennai"]),
            ("Monthly Salary (₹) *", "salary", "entry"),
            ("Rating (1-5)", "rating", ["1", "2", "3", "4", "5"]),
            ("Status", "status", ["Active", "Resigned"])
        ]

        for r, (lbl, key, widget_type) in enumerate(fields):
            tk.Label(form, text=lbl, bg="white", fg="#334155", font=("Segoe UI", 9)).grid(row=r, column=0, sticky="w", pady=4)
            if widget_type == "entry":
                tk.Entry(form, textvariable=self.vars[key], width=24, font=("Segoe UI", 9), relief="solid", bd=1).grid(row=r, column=1, pady=4, padx=(8, 0))
            else:
                ttk.Combobox(form, textvariable=self.vars[key], values=widget_type, width=22, state="readonly").grid(row=r, column=1, pady=4, padx=(8, 0))

        btn_box = tk.Frame(form, bg="white")
        btn_box.grid(row=len(fields), column=0, columnspan=2, pady=(14, 4))

        tk.Button(btn_box, text="Add", bg="#0F4C81", fg="white", width=9, font=("Segoe UI", 9, "bold"), relief="flat", command=self.add_record).grid(row=0, column=0, padx=3, pady=3)
        tk.Button(btn_box, text="Update", bg="#0284C7", fg="white", width=9, font=("Segoe UI", 9, "bold"), relief="flat", command=self.update_record).grid(row=0, column=1, padx=3, pady=3)
        tk.Button(btn_box, text="Delete", bg="#DC2626", fg="white", width=9, font=("Segoe UI", 9, "bold"), relief="flat", command=self.delete_record).grid(row=1, column=0, padx=3, pady=3)
        tk.Button(btn_box, text="Clear", bg="#64748B", fg="white", width=9, font=("Segoe UI", 9, "bold"), relief="flat", command=self.clear_form).grid(row=1, column=1, padx=3, pady=3)

        # Right Table & Filter Panel
        right = tk.Frame(main, bg="white", bd=1, relief="solid", highlightbackground="#CBD5E1", highlightthickness=1)
        right.pack(side="right", fill="both", expand=True)

        filter_bar = tk.Frame(right, bg="white", pady=10, padx=12)
        filter_bar.pack(fill="x")
        tk.Label(filter_bar, text="Search:", bg="white", font=("Segoe UI", 9, "bold")).pack(side="left")
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *_: self.refresh_table())
        tk.Entry(filter_bar, textvariable=self.search_var, width=26, relief="solid", bd=1).pack(side="left", padx=(6, 16))

        tk.Label(filter_bar, text="Department:", bg="white", font=("Segoe UI", 9, "bold")).pack(side="left")
        self.dept_filter_var = tk.StringVar(value="All")
        cb = ttk.Combobox(filter_bar, textvariable=self.dept_filter_var, state="readonly", width=22,
                          values=["All", "Engineering & IT", "Sales & Marketing", "Finance & Accounts", "Human Resources", "Operations & Supply", "Customer Support"])
        cb.pack(side="left", padx=6)
        cb.bind("<<ComboboxSelected>>", lambda _: self.refresh_table())

        cols = ("Employee_ID", "Full_Name", "Department", "Designation", "Work_Location", "Monthly_Salary_INR", "Performance_Rating", "Employment_Status")
        self.tree = ttk.Treeview(right, columns=cols, show="headings")
        headers = ["Emp ID", "Full Name", "Department", "Designation", "Location", "Salary (₹)", "Rating", "Status"]
        widths = [85, 145, 140, 145, 95, 95, 60, 80]
        for c, h, w in zip(cols, headers, widths):
            self.tree.heading(c, text=h)
            self.tree.column(c, width=w, anchor="center" if c in ["Employee_ID", "Performance_Rating", "Employment_Status"] else "w")

        vsb = ttk.Scrollbar(right, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True, padx=(10, 0), pady=(0, 10))
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

    def refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        df = self.db.fetch_all(self.search_var.get().strip(), self.dept_filter_var.get())
        for _, row in df.iterrows():
            self.tree.insert("", "end", values=(
                row["Employee_ID"], row["Full_Name"], row["Department"], row["Designation"],
                row["Work_Location"], f"₹{row['Monthly_Salary_INR']:,.0f}", row["Performance_Rating"], row["Employment_Status"]
            ))
        kpis = self.db.get_kpis()
        self.kpi_vars["total"].set(f"{kpis['total']:,}")
        self.kpi_vars["active"].set(f"{kpis['active']:,}")
        self.kpi_vars["attrition"].set(f"{kpis['attrition']:.1f}%")
        self.kpi_vars["payroll"].set(f"₹{kpis['payroll']/1e5:.2f}L")
        self.kpi_vars["avg_sal"].set(f"₹{kpis['avg_sal']:,.0f}")

    def on_row_select(self, _):
        sel = self.tree.selection()
        if not sel:
            return
        vals = self.tree.item(sel[0], "values")
        self.vars["emp_id"].set(vals[0])
        self.vars["name"].set(vals[1])
        self.vars["dept"].set(vals[2])
        self.vars["role"].set(vals[3])
        self.vars["loc"].set(vals[4])
        self.vars["salary"].set(str(vals[5]).replace("₹", "").replace(",", ""))
        self.vars["rating"].set(str(vals[6]))
        self.vars["status"].set(vals[7])

    def add_record(self):
        emp_id = self.vars["emp_id"].get().strip()
        name = self.vars["name"].get().strip()
        email = self.vars["email"].get().strip() or f"{emp_id.lower()}@corpindia.in"
        role = self.vars["role"].get().strip()
        if not emp_id or not name or not role or not self.vars["salary"].get().strip():
            messagebox.showwarning("Validation", "Please fill Employee ID, Name, Designation, and Salary.")
            return
        try:
            sal = float(self.vars["salary"].get())
            age = int(self.vars["age"].get())
            rating = int(self.vars["rating"].get())
            rec = (emp_id, name, email, self.vars["gender"].get(), age, self.vars["edu"].get(),
                   self.vars["dept"].get(), role, self.vars["loc"].get(), datetime.now().strftime("%Y-%m-%d"),
                   0.5, sal, rating, self.vars["overtime"].get(), self.vars["status"].get())
            self.db.add_employee(rec)
            self.refresh_table()
            self.clear_form()
            messagebox.showinfo("Success", f"Employee {emp_id} added successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update_record(self):
        emp_id = self.vars["emp_id"].get().strip()
        if not emp_id:
            messagebox.showwarning("Select Record", "Select an employee row first.")
            return
        try:
            self.db.update_employee(
                emp_id, self.vars["name"].get().strip(), self.vars["dept"].get(),
                self.vars["role"].get().strip(), self.vars["loc"].get(),
                float(self.vars["salary"].get()), int(self.vars["rating"].get()),
                self.vars["status"].get()
            )
            self.refresh_table()
            messagebox.showinfo("Updated", f"Employee {emp_id} updated.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete_record(self):
        emp_id = self.vars["emp_id"].get().strip()
        if not emp_id:
            return
        if messagebox.askyesno("Confirm Delete", f"Delete employee {emp_id}?"):
            self.db.delete_employee(emp_id)
            self.refresh_table()
            self.clear_form()

    def clear_form(self):
        for k in ["emp_id", "name", "email", "role", "salary"]:
            self.vars[k].set("")

    def show_analytics_popup(self):
        df = self.db.fetch_all()
        summary = df.groupby("Department").agg(
            Staff=("Employee_ID", "count"),
            Avg_Salary=("Monthly_Salary_INR", "mean"),
            Monthly_Payroll=("Monthly_Salary_INR", "sum"),
            Attrition_Pct=("Employment_Status", lambda s: (s == "Resigned").mean() * 100)
        ).reset_index()

        win = tk.Toplevel(self.root)
        win.title("Departmental HR & Payroll Analytics")
        win.geometry("680x320")
        tree = ttk.Treeview(win, columns=("Dept", "Staff", "AvgSal", "Payroll", "Attr"), show="headings")
        for col, h in zip(("Dept", "Staff", "AvgSal", "Payroll", "Attr"),
                          ("Department", "Headcount", "Avg Salary (₹)", "Monthly Payroll (₹)", "Attrition %")):
            tree.heading(col, text=h)
            tree.column(col, width=130, anchor="center")
        for _, r in summary.iterrows():
            tree.insert("", "end", values=(
                r["Department"], int(r["Staff"]), f"₹{r['Avg_Salary']:,.0f}",
                f"₹{r['Monthly_Payroll']:,.0f}", f"{r['Attrition_Pct']:.1f}%"
            ))
        tree.pack(fill="both", expand=True, padx=12, pady=12)

if __name__ == "__main__":
    root = tk.Tk()
    app = HRManagementApp(root)
    root.mainloop()
