# Employee Management System (CRUD Operations using Dictionary)

employees = {}

def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    age = input("Enter Age: ")
    salary = input("Enter Salary: ")
    department = input("Enter Department: ")

    employees[emp_id] = {
        'name': name,
        'age': age,
        'salary': salary,
        'department': department
    }
    print("Employee added successfully")

def view_employees():
    if not employees:
        print(" no employees added yet")
    else:
        for emp_id, details in employees.items():
            print(f"ID:{emp_id} | Name: { details['name']} | Age:{details['age']} | salary:{details['salary']} | department: {details['department']}")
def update_employee():
    emp_id = input("enter employee ID to update:")
    if emp_id in employees:
        name = input ("enter new name or leave blank to skip:")
        age = input ("enter new age or leave blank to skip:")
        salary = input ("enter new salary or leave blank to skip:")
        department= input ("enter new department or leave blank to skip:")
        if name:
            employees[emp_id]["emp_id"]=emp_id
            
            employees[emp_id]['name'] = name
            if age:
                employees[emp_id]['age'] = age
            if salary:
                employees[emp_id]['salary'] = salary
            if department:
                employees[emp_id]['department'] = department
            print ("employee updated successfully")
        else:
            print ("employee id is not found")
def remove_employee():
    emp_id = input (" enter employee ID to remove:")
    if emp_id in employees:
        del employees[emp_id]
        print ("employee id is not found")
def main():
    while True:
        print("\n== Employee Management System ===")
        print (" 1. Add Employee")
        print (" 2. View All Employees")
        print ("3. Update Employee")
        print ("4. Remove Employee")
        print ("5. Exit")
        choice = input ("Enter Your Choice:")
        if choice =='1':
            add_employee()
        elif choice =='2':
            view_employees()
        elif choice =='3':
            update_employee()
        elif choice =='4':
            remove_employee()
        elif choice =='5':
            print ("Exiting program..")
            break
        else:
            print ("Invalid choice , plaease try again") 
if __name__ == "__main__":
    main()