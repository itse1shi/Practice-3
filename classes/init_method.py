class Person:
    def __init__(self, name, age):
        # This is the constructor method (__init__).
        # It is automatically called when a new object of Person is created.
        # self.name and self.age are instance variables, unique to each object.
        self.name = name
        self.age = age

p1 = Person("Emil", 36)  
# Creates an object p1 of the Person class.
# Calls __init__ automatically:
# self.name = "Emil", self.age = 36

print(p1.name)  
# Accesses the instance variable 'name' of object p1.
# Output: Emil

print(p1.age)  
# Accesses the instance variable 'age' of object p1.
# Output: 36
