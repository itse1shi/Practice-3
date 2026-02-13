class Animal:
    def speak(self):
        print("Some generic sound")

class Cat(Animal):
    def speak(self):
        # This overrides the parent method
        print("Meow")

cat1 = Cat()
cat1.speak()  
# Output: Meow
