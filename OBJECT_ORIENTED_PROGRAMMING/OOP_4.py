
class Employee:
    CompanyName = "Marvellous"    # class Variables

    def __init__(self, A, B, C):  # constructor
        print("Inside constructor")
        self.Name = A             # instance variables
        self.Salary = B           # instance variables
        self.City = C             # instance variables

    def __del__(self):            # destructor
        print("Inside destructor")

    def DisplayInfo(self):        # instance method
        print("Inside instance method displayinfo ")
        print("Employee name   : " +self.Name)
        print("Employee Salary :",self.Salary)
        print("Employee City   : " +self.City)

    @classmethod                     # decorator
    def DisplayCompanyDetails(cls):
        print("Cls",cls)  # class method
        print("Inside class method DisplayCompanyDetails ")
        print("Company name : "+cls.CompanyName)  # it is like Employee.CompanyName
    
    @staticmethod
    def DisplayCompanyPolicy():
        print("Inside static method DisplayCompanyPolicy ")
        print("All employees are 18 +")
        print("Working hours are 9 yo 6")
        print("Holidays : Saturday & sunday")


        
def main():
    print("class variable  : "+Employee.CompanyName)
    Employee.DisplayCompanyDetails()

    Emp1 = Employee("Rahul",15000,"Pune")  # object creation
    Emp2 = Employee("Pooja",25000,"Mumbai") # object creation 

   
    Emp1.DisplayInfo()
    print("Employee name   : " +Emp2.Name)
    print("Employee Salary :",Emp2.Salary)
    print("Employee City   : " +Emp2.City)

    Employee.DisplayCompanyPolicy()

    del Emp1
    del Emp2

if __name__ == "__main__":
    main()