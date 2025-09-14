
class Employee:
    CompanyName = "Marvellous"  # class Variables

    def __init__(self, A, B, C):
        print("Inside constructor")
        self.Name = A             # instance variables
        self.Salary = B           # instance variables
        self.City = C             # instance variables

    def __del__(self):
        print("Inside destructor")

def main():
    print("class variable  : "+Employee.CompanyName)

    Emp1 = Employee("Rahul",15000,"Pune")
    Emp2 = Employee("Pooja",25000,"Mumbai")

    print("Employee name   : " +Emp1.Name)
    print("Employee Salary :",Emp1.Salary)
    print("Employee City   : " +Emp1.City)



if __name__ == "__main__":
    main()