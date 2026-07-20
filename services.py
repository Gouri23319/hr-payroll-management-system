from model import Employee
from database import Database

class PayrollSystem:
    def __init__(self):
        self.db = Database()
        self.employees = {}
        self.load_data()

    def add_employee(self, e_id, name, salary, email):
        if e_id in self.employees:
            print("Employee already exists")
            return

        emp = Employee(e_id, name, salary, email)
        self.employees[e_id] = emp
        self.db.insert_employee(e_id, name, salary, email)
        print("Employee added")

    def view_employees(self):
        if not self.employees:
            print("No employees found")
            return

        for emp in self.employees.values():
            print(emp.e_id, emp.name, emp.salary, emp.email)

    def update_employee(self, e_id, name=None, salary=None, email=None):
        if e_id not in self.employees:
            print("Employee not found")
            return

        emp = self.employees[e_id]

        if email is not None and email != emp.email:
            existing_emails = [e.email for eid, e in self.employees.items() if eid != e_id]
            if email in existing_emails:
                print("Email already exists")
                return
            emp.email = email
            self.db.update_email(e_id, email)

        if name is not None:
            emp.name = name
            self.db.update_name(e_id, name)

        if salary is not None:
            emp.salary = salary
            self.db.update_salary(e_id, salary)

        print("Updated successfully")

    def delete_employee(self, e_id):
        if e_id in self.employees:
            del self.employees[e_id]
            self.db.delete_employee(e_id)
            print("Deleted successfully")
        else:
            print("Employee not found")

    def generate_payslip(self, e_id):
        if e_id not in self.employees:
            print("Employee not found")
            return

        emp = self.employees[e_id]
        emp.display_payslip()

    def load_data(self):
        rows = self.db.fetch_all()
        for row in rows:
            e_id, name, salary, email = row
            emp = Employee(e_id, name, salary, email)
            self.employees[e_id] = emp