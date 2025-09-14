class Base:
    def Display(self):
        print("Inside Base Display")

class Derived(Base):
    def Display(self):
        print("Inside Derived Display")

def main():
    bobj = Base()
    dobj = Derived()

    bobj.Display()  # base display
    dobj.Display()  # derived display

if __name__ == "__main__":
    main()