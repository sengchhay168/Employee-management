from System.employee import BaseEmployee, Manager, HourlyWorker
from System.interface import Decoration

class EmployeeManagement :
    def __init__(self) :
        self.employees = []

    def add_employee(self, employee) :
       for emp in self.employees:
           if emp.emp_id == employee.emp_id :
               print(f"Error: Employee with ID {employee.emp_id} already exists!")
               return
           
       self.employees.append(employee)
       print(f"Employee {employee.name} added succcessfully!")

    def view_all_employees(self):
        # Check if the list is empty
        if not self.employees:  # This is a clean Python way to say "if len(self.employees) == 0"
            print("\n----------------- Employee Directory -------------------")
            print("            No employees found in the system  ")
            print("----------------------------------------------------------")
            return # Stop here since there is nothing to print

        # Loop through and display each employee
        print("\n----------------- Employee Directory -------------------")
        Decoration.table_header()
        for emp in self.employees:
            print(emp.get_details())
        print("----------------------------------------------------------")

    def search_employee(self, emp_id):
        for emp in self.employees:
            if emp.emp_id == emp_id:
                print("\n--------------------Employee Found -----------------------")
                print(emp.get_details())
                print("----------------------------------------------------------")
                return emp  # We return the object so Update/Delete can reuse this method!
        
        # If the loop finishes and nothing matches
        print(f"Employee with ID {emp_id} not found.")
        return None
    
    def delete_employee(self, emp_id):
        # We search through the list to find the employee object
        for emp in self.employees:
            if emp.emp_id == emp_id:
                self.employees.remove(emp)  # Removes the object from the list
                print(f"Employee with ID {emp_id} has been deleted successfully.")
                return True
        
        print(f"Delete failed: Employee with ID {emp_id} not found.")
        return False
    
    def update_employee_pay(self, emp_id, val1, val2):
        # 1. Look for the employee by ID
        for emp in self.employees:
            if emp.emp_id == emp_id:
                # 2. Use the setter method that just created!
                # Because of polymorphism, both classes use the exact same method name
                emp.update_pay_info(val1, val2)
                return True
                
        return False

