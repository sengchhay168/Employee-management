from System.employee import Manager, HourlyWorker
from System.system import EmployeeManagement
from System.interface import Decoration
import time

# Create a function to protect the code 
def main() :
     
     Decoration.welcome_screen()

     system_database = EmployeeManagement()

     while True :
          Decoration.option_header()
          options = input("⚡ AWAITING INPUT >>" )

          match options :
               case "1" :
                    print("\n" + "-"*40)
                    print("      [ NEW MANAGER REGISTRATION ]")
                    print("-"*40)
                    emp_id = input("  • Enter Employee ID: ")
                    name = input("  • Enter Full Name: ")
                    dept = input("  • Enter Department: ")  

                    salary = Decoration.get_float_input("  • Enter Monthly Base Salary: $")
                    bonus = Decoration.get_float_input("  • Enter Monthly Management Bonus: $")
                    
                    new_manager = Manager(emp_id, name, dept, salary, bonus)
                    system_database.add_employee(new_manager)

               case "2" :
                       print("\n  [ REGISTER NEW HOURLY WORKER ]")
                       emp_id = input("  • Enter ID: ")
                       name = input("  • Enter Name: ")
                       dept = input("  • Enter Department: ")
                       hours = Decoration.get_float_input("  • Enter Hours Worked: ")
                       rate = Decoration.get_float_input("  • Enter Hourly Rate: $")
    
                       new_worker = HourlyWorker(emp_id, name, dept, hours, rate)
                       system_database.add_employee(new_worker)

               case "3":
       
                      system_database.view_all_employees()
                      print("=" * 57) 
                      
               case "4" :
                      print("Checking...")
                      time.sleep(2.5)
                      if not system_database.employees:
                         print("No Employees found in the System!")
                         continue
                      else :
                           print("\n    [ SEARCH EMPLOYEE ]")

                      search_id = input("Enter Employee's ID :")

                      Decoration.table_header()
                      system_database.search_employee(search_id)
                      print("=" * 57)
                      

               case "5" :
                      if not system_database.employees:
                         print("No Employees found in the System!")
                         continue
                      else:
                           
                      
                         print("\n    [ MODIFY PAYMENT INFO ]")
                         search_id = input("Enter Employee's ID to modify: ")
            
            #  Look up the employee in the database first to see who they are
          
                         found_employee = None
                         for emp in system_database.employees:
                              if emp.emp_id == search_id:
                                   found_employee = emp
                                   break
            
            # 2. If they exist, ask the correct questions!
                         if found_employee:
                              print("Finding...")
                              time.sleep(2.5)
                              print(f"Target Acquired: {found_employee.name} ({found_employee.job_title})")
                
                              if found_employee.job_title == "Manager":
                                   val1 = Decoration.get_float_input("  • Enter New Base Salary: $")
                                   val2 = Decoration.get_float_input("  • Enter New Management Bonus: $")
                                   print("Updating...")
                                   time.sleep(2.5)

                              else:
                                   val1 = Decoration.get_float_input("  • Enter New Hours Worked: ")
                                   val2 = Decoration.get_float_input("  • Enter New Hourly Rate: $")
                                   print("Updating...")
                                   time.sleep(2.5)
                   
                              system_database.update_employee_pay(search_id, val1, val2)
                              print("[✓] Payment matrix successfully reconfigured.")
                    
                         else:
                              print(f"[X] Modification aborted: ID {search_id} does not exist.")


               case "6" :
                    if not system_database.employees:
                         print("No Employees found in the System!")
                         continue
                    else :
                          print("\n    [ DELETE EMPLOYEE ]")
                          search_id = input("Enter Employee's ID to remove:")

                          system_database.delete_employee(search_id)


               case "0" :
                    print("\n" + "=" * 50)
                    print("  ⚠️ SHUTTING DOWN CORE DIRECTORY ENGINE...")
                    print("  [✓] Session closed safely. Goodbye!")
                    print("=" * 50 + "\n")
                    break 
               
               case _ :
                    
                    print("Invalid Options!")

# Add this also help protect the code
if __name__ == "__main__":
    main()





    
     
