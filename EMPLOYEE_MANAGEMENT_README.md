# Employee Management System

A small command-line program in Python for managing employee records with a dictionary. It supports adding, viewing, updating, and removing employees during a single run of the program.

## Features

- Add an employee with an ID, name, age, salary, and department
- View all employee records
- Update an employee's details
- Remove an employee by ID
- Use a numbered menu to select an action

## Screenshot

Example of adding an employee from the command-line menu:

![Employee Management System showing an employee being added](employee-management-screenshot.png)

## Requirements

- Python 3
- A terminal or command prompt

The program uses only Python's standard library; no additional packages are needed.

## Run

Save the program code as `employee_management.py`, then run:

```bash
python employee_management.py
```

If your system uses `python3` as the command, run:

```bash
python3 employee_management.py
```

## How to use

Choose an option from the menu:

1. **Add Employee** — enter an employee ID and the employee's details.
2. **View All Employees** — display the records currently in memory.
3. **Update Employee** — enter an ID and provide any details to change.
4. **Remove Employee** — enter the ID of the employee to remove.
5. **Exit** — close the program.

Employee IDs are dictionary keys, so adding an employee with an ID that already exists replaces the existing record. Records are held in memory only and are cleared when the program exits.

## Note about the pasted code

The code needs a few small logic corrections for the update and remove actions to work as described: updates should be applied independently when each field is nonblank, and the missing-ID and success messages should be printed in the matching branches. The `if __name__ == "__main__":` line should also use Python's exact spelling and quotes. This README describes the intended behavior of those menu options.
