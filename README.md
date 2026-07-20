# HR Payroll Management System

A Python console application for managing employee payroll records, with persistent storage in SQLite and analytics via Power BI.

## Features

- Add, view, update, and delete employee records
- Slab-wise income tax calculation (FY 2025-26 new tax regime), including:
  - Standard deduction
  - Marginal (slab-by-slab) tax computation
  - Section 87A rebate
  - Health & Education Cess
  - Employee Provident Fund (PF) deduction
  - Professional Tax deduction
- Automated payslip generation
- Power BI dashboard connected live to the SQLite database via ODBC

## Tech Stack

- Language: Python
- Database: SQLite
- Connectivity: ODBC (SQLite3 ODBC Driver)
- Analytics / BI: Power BI, DAX

## Project Structure

main.py - Entry point, console menu
services.py - Business logic (PayrollSystem class)
model.py - Employee class, salary and tax calculations
database.py - SQLite database layer

## How to Run

1. Clone this repository
   git clone https://github.com/Gouri23319/hr-payroll-management-system.git
2. Ensure Python 3 is installed
3. Navigate into the project folder and run:
   python main.py
4. Use the on-screen menu to add employees, update records, and generate payslips. A payroll.db SQLite file is created automatically on first run.

## Menu Options

1. Add Employee
2. View Employees
3. Update Employee (name, salary, and/or email)
4. Delete Employee
5. Generate Payslip
6. Exit

## Payslip Calculation Logic

Each payslip is calculated as follows:

- HRA = 20% of Basic salary
- Gross = Basic + HRA
- Taxable Income = (Gross x 12) - Standard Deduction (Rs 75,000)
- Income Tax = computed slab-by-slab per FY 2025-26 new regime rates, with Section 87A rebate applied (nil tax if taxable income is less than or equal to Rs 12,00,000), plus 4% Health & Education Cess
- PF Deduction = 12% of Basic salary
- Professional Tax = flat Rs 200/month (if Gross > Rs 15,000)
- Net Pay = Gross - Income Tax - PF - Professional Tax

## Power BI Integration

The SQLite database (payroll.db) is connected to Power BI Desktop via an ODBC DSN (SQLite3 ODBC Driver), enabling a live, refreshable dashboard with:

- Total payroll cost and total net payout (cards)
- Net pay by employee (bar chart)
- Tax contribution share by employee (donut chart)
- Full payroll register (table)

DAX measures and calculated columns replicate the same slab-wise tax logic used in the Python application, ensuring the dashboard numbers match generated payslips exactly.

## Author

Gouri K
