class Dog:
    species = "Canine"  
    # This is a class variable, shared by all objects of Dog.

    def __init__(self, name):
        self.name = name  
        # This is an instance variable, unique to each Dog object.

dog1 = Dog("Rex")
dog2 = Dog("Buddy")

print(dog1.name, dog1.species)  
# Output: Rex Canine

print(dog2.name, dog2.species)  
# Output: Buddy Canine

Dog.species = "Dog"  
# Changing the class variable for all objects

print(dog1.species)  # Output: Dog
print(dog2.species)  # Output: Dog



class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        # Instance method calculates area using self.
        return self.length * self.width

    def perimeter(self):
        # Instance method calculates perimeter.
        return 2 * (self.length + self.width)

rect1 = Rectangle(5, 3)
rect2 = Rectangle(7, 4)

print(rect1.area())       # Output: 15
print(rect1.perimeter())  # Output: 16

print(rect2.area())       # Output: 28
print(rect2.perimeter())  # Output: 22
