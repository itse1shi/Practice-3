class Person:
    # This defines a class named Person.
    
    def __init__(self, name, age):
        # Constructor method called automatically when creating an object.
        # self.name and self.age are instance variables.
        self.name = name  
        self.age = age

    def greet(self):
        # Instance method that prints a greeting using the object's data.
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

# Creating objects (instances) of the Person class
person1 = Person("Alice", 25)  
person2 = Person("Bob", 30)

person1.greet()  
# Output: Hello, my name is Alice and I am 25 years old.

person2.greet()  
# Output: Hello, my name is Bob and I am 30 years old.



class Person:
    def __init__(self, name, age):
        # Constructor method (__init__) is called automatically when creating an object.
        # self.name and self.age are instance variables, unique to each object.
        self.name = name
        self.age = age

    def myfunc(self):
        # Instance method that prints a greeting using the object's name
        print("Hello my name is " + self.name)


p1 = Person("John", 36)  
# Creates an object p1 of type Person
# Calls __init__ automatically:
# self.name = "John", self.age = 36

del p1  
# Deletes the object p1 from memory
# After this line, p1 no longer exists

print(p1)  
# ERROR! This will raise a NameError because p1 has been deleted



class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

my_car = Car("Toyota", "Corolla")

# Modifying instance variables
my_car.model = "Camry"  
print(my_car.brand, my_car.model)  # Output: Toyota Camry

# Deleting instance variables
del my_car.brand  
# print(my_car.brand)  # This would raise an AttributeError
