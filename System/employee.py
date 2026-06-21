from abc import ABC, abstractmethod

class BaseEmployee(ABC) :
    def __init__(self, emp_id, name, department, job_title) :
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.job_title = job_title

    @abstractmethod
    def calculate_pay(self) :
        pass

    @abstractmethod
    def get_details(self) :
        pass

class Manager(BaseEmployee) :
    def __init__(self, emp_id, name, department, salary, bonus) :
        super().__init__(emp_id, name, department, "Manager")
        self.__salary = salary
        self.__bonus = bonus

    def calculate_pay(self) :
        return self.__salary + self.__bonus
    
    def get_details(self):
        return f"{self.name:20} {self.emp_id:12} {self.department:15} ${self.calculate_pay():,.2f}"    
    
    def update_pay_info(self, new_salary, new_bonus):
        if new_salary > 0 and new_bonus >= 0:
            self.__salary = new_salary
            self.__bonus = new_bonus
            print("Manager pay information updated successfully!")
        else:
            print("Error: Invalid salary or bonus amounts.")
    
class HourlyWorker(BaseEmployee) :
    def __init__(self, emp_id, name, department, hour_work, hourly_rate) :
        super().__init__(emp_id, name, department, "HourlyWorker")
        self.__hour_work  = hour_work
        self.__hourly_rate = hourly_rate

    def calculate_pay(self) :
        return self.__hourly_rate * self.__hour_work
    
    def get_details(self) :
        return f"{self.name:20} {self.emp_id:12} {self.department:15} ${self.calculate_pay():,.2f}"

    def update_pay_info(self, new_hours, new_rate):
        if new_hours >= 0 and new_rate > 0:
            self.__hour_work = new_hours
            self.__hourly_rate = new_rate
            print("Hourly worker pay information updated successfully!")
        else:
            print("Error: Invalid hours or rate amounts.")

