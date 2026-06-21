
class Decoration :

    @staticmethod
    def option_header() :
        print("// =================================================== \\")
        print("||             EMPLOYEE DIRECTORY ENGINE v1.0          ||")
        print("\\ =================================================== //")
        print("[1] ► Register a Manager")
        print("[2] ► Register an Hourly Worker")
        print("[3] ► Display All Records")
        print("[4] ► Find Employee by ID")
        print("[5] ► Modify Payment Info")
        print("[6] ► Remove Employee Record")
        print("[0] ► Shutdown System")
        print("// =================================================== \\")
    
    @staticmethod
    def table_header() :
        print("=========================================================")
        print(f"{'Name':20} {'ID':12} {'Department':15} {'Salary':10}")
        print("=========================================================")

    @staticmethod
    def welcome_screen():
        print("=" * 65)
        print(r"""
  ______ __  __ _____  _      ____  __     ______ ______ 
 |  ____|  \/  |  __ \| |    / __ \ \ \   / /  ____|  ____|
 | |__  | \  / | |__) | |   | |  | | \ \_/ /| |__  | |__   
 |  __| | |\/| |  ___/| |   | |  | |  \   / |  __| |  __|  
 | |____| |  | | |    | |___| |__| |   | |  | |____| |____ 
 |______|_|  |_|_|    |______\____/    |_|  |______|______|
                                                           
   _____ __     _______ _______ ______ __  __              
  / ____|\ \   / / ____|__   __|  ____|  \/  |             
 | (___   \ \_/ / (___    | |  | |__  | \  / |             
  \___ \   \   / \___ \   | |  |  __| | |\/| |             
  ____) |   | |  ____) |  | |  | |____| |  | |             
 |_____/    |_| |_____/   |_|  |______|_|  |_|             
        """)
        print("          SECURE INTERFACE CONNECTION ACTIVATED")
        print("=" * 65)

    @staticmethod
    def get_float_input(prompt_text):
        while True:
            try:
                # 1. Try to take input and convert it to a float
                value = float(input(prompt_text))
                return value # If successful, break loop and return the number
            except ValueError:
                # 2. If it crashes, catch the error and keep the loop spinning!
                print("   ⚠️ ERROR: Invalid amount. Please enter numbers only (e.g., 2500 or 15.50).")