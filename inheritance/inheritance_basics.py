class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound.")

class Dog(Animal):
    # Dog inherits from Animal
    pass

dog1 = Dog("Buddy")
dog1.speak()  
# Output: Buddy makes a sound.
