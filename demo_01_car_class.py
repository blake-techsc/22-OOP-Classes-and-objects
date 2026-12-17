class Car:
    # __init__ is ran when you first create an object from the class
    # "self" refers to the actual instance of the object that is created
    # This is the CONSTRUCTOR - It is called only ONCE when the object is created
    def __init__(self, model, year, color, for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale
    def drive(self): # you must include in "self" if you want it to work with current instance
        # self is the reference to the current object
        # notice, to access values associated to thr current instance, you say "self"
        print(f"You drive the {self.year} {self.model}, which is {self.color}")

# Create 3 car objects: 
car1 = Car("Mustang", 2024, "red", False) # this line triggers the constructor
car2 = Car("Corvette", 2025, "blue", True)
car3 = Car("Charger", 2026, "yellow", True)

car1.drive()
car2.drive()

if __name__ == "__main__":
    # Create 3 car objects: 
    car1 = Car("Mustang", 2024, "red", False) # this line triggers the constructor
    car2 = Car("Corvette", 2025, "blue", True)
    car3 = Car("Charger", 2026, "yellow", True)
    
    car1.drive()
    car2.drive()