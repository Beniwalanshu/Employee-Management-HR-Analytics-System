-- MySQL Database Schema & HR Analytics Queries
-- Compatible with MySQL 8.0+ / MySQL Workbench

CREATE DATABASE IF NOT EXISTS hr_analytics_db;
USE hr_analytics_db;

DROP TABLE IF EXISTS employees;
CREATE TABLE employees (
    Employee_ID VARCHAR(15) PRIMARY KEY,
    Full_Name VARCHAR(100) NOT NULL,
    Email VARCHAR(120) UNIQUE NOT NULL,
    Gender VARCHAR(15),
    Age INT CHECK (Age >= 18),
    Education VARCHAR(40),
    Department VARCHAR(60) NOT NULL,
    Designation VARCHAR(80) NOT NULL,
    Work_Location VARCHAR(50),
    Join_Date DATE,
    Tenure_Years DECIMAL(4,1),
    Monthly_Salary_INR DECIMAL(12,2) NOT NULL,
    Performance_Rating INT CHECK (Performance_Rating BETWEEN 1 AND 5),
    Overtime VARCHAR(5),
    Employment_Status VARCHAR(20) DEFAULT 'Active'
);

-- 1. Department-wise Headcount, Monthly Payroll & Average Salary
SELECT 
    Department,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Employment_Status = 'Active' THEN 1 ELSE 0 END) AS Active_Staff,
    ROUND(SUM(Monthly_Salary_INR), 2) AS Monthly_Payroll_INR,
    ROUND(AVG(Monthly_Salary_INR), 2) AS Avg_Salary_INR,
    ROUND(AVG(Performance_Rating), 2) AS Avg_Rating
FROM employees
GROUP BY Department
ORDER BY Monthly_Payroll_INR DESC;

-- 2. Attrition Rate Analysis by Department & Overtime
SELECT 
    Department,
    Overtime,
    COUNT(*) AS Total_Staff,
    SUM(CASE WHEN Employment_Status = 'Resigned' THEN 1 ELSE 0 END) AS Resigned_Count,
    ROUND(SUM(CASE WHEN Employment_Status = 'Resigned' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS Attrition_Rate_Pct
FROM employees
GROUP BY Department, Overtime
ORDER BY Attrition_Rate_Pct DESC;

-- 3. Top 10 Highest Paid Employees across Locations
SELECT 
    Employee_ID, Full_Name, Department, Designation, Work_Location, Monthly_Salary_INR, Performance_Rating
FROM employees
WHERE Employment_Status = 'Active'
ORDER BY Monthly_Salary_INR DESC
LIMIT 10;
