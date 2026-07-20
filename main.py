from services import PayrollSystem
system = PayrollSystem()
while True:
    print("---------------------------------")
    print("HR Payroll System")
    print("---------------------------------")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. update")
    print("4. delete")
    print("5. generate payslip")
    print("6. exit")

    print("---------------------------------")

    choice = input("Enter your choice: ")
    if choice == '1':
        print("Adding a new employee...")
        e_id=int(input("Enter employee ID: "))
        if e_id in system.employees:
            print("Employee already exists")
            continue
        ename= input("Enter employee name: ")
        salary = float(input("Enter employee salary: "))
        email = input("Enter employee email: ")
        if email in [emp.email for emp in system.employees.values()]:
            print("Email already exists")
            continue
        system.add_employee(e_id, ename, salary, email)

    elif choice == '2':
        system.view_employees()

    elif choice == '3':
        e_id=int(input("Enter employee ID to update: "))
        if e_id not in system.employees:
            print("Employee not found")
            continue

        print("What do you want to update?")
        print("1. Name")
        print("2. Salary")
        print("3. Email")
        print("4. All")
        sub_choice = input("Enter your choice: ")

        new_name = None
        new_salary = None
        new_email = None

        if sub_choice == '1':
            new_name = input("Enter new name: ")
        elif sub_choice == '2':
            new_salary = float(input("Enter new salary: "))
        elif sub_choice == '3':
            new_email = input("Enter new email: ")
        elif sub_choice == '4':
            new_name = input("Enter new name: ")
            new_salary = float(input("Enter new salary: "))
            new_email = input("Enter new email: ")
        else:
            print("Invalid choice")
            continue

        system.update_employee(e_id, name=new_name, salary=new_salary, email=new_email)

    elif choice == '4':
        e_id=int(input("Enter employee ID to delete: "))
        system.delete_employee(e_id)

    elif choice == '5':
        e_id=int(input("Enter employee ID to generate payslip: "))
        system.generate_payslip(e_id)

    elif choice == '6':
        print("Exit")
        break
    else:
        print("Invalid choice. Please try again.")