class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, my name is {self.name}")

class Student(Person):
    def __init__(self, name, student_id):
        super().__init__(name)  
        # Calls the __init__ of the parent class to set self.name
        self.student_id = student_id

    def greet(self):
        super().greet()  
        # Calls the greet method from the parent class
        print(f"My student ID is {self.student_id}")

student1 = Student("Alice", "S123")
student1.greet()
# Output:
# Hello, my name is Alice
# My student ID is S123
