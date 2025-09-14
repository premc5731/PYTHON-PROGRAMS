
class Circle:
    PI = 3.14

    def __init__(self,A):
        print("Inside Circle constructor")
        self.Radius = A

    def CalculateArea(self):
        Ans = 0.0
        Ans = Circle.PI * self.Radius * self.Radius
        return Ans

class CircleX(Circle):
    def __init__(self,A):
        print("Inside Circlex constructor")
        super().__init__(A)

    def CalculateCircumference(self):
        Ans = 0.0
        Ans = 2 * Circle.PI * self.Radius
        return Ans

# init method of child class overide the init method of parent class
# os we have to explicitly call the init method of parent i.e super().__init__(A)
def main():
    obj = CircleX(10.5)
    Ret = obj.CalculateArea()
    print("Area of circle is : ",Ret)

    Ret = obj.CalculateCircumference()
    print("Circumference of circle is :",Ret)

if __name__ == "__main__":
    main()