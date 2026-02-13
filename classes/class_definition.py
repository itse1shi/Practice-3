# Class — шаблон для объектов.
# Object — конкретный экземпляр класса.
# __init__() — конструктор, вызывается при создании объекта, чтобы инициализировать его свойства.
# self — ссылка на текущий объект, позволяет работать с его свойствами и методами.
# Instance variables — принадлежат конкретному объекту.
# Class variables — общие для всех объектов класса.



class MyClass:
    x = 5  
    # This is a class variable.
    # It is shared by all instances (objects) of MyClass.
    # Every object will have access to this variable unless it is overridden.

p1 = MyClass()  
# Creates an object p1 of type MyClass

p2 = MyClass()  
# Creates an object p2 of type MyClass

p3 = MyClass()  
# Creates an object p3 of type MyClass

print(p1.x)  
# Accesses the class variable x through object p1.
# Output: 5

print(p2.x)  
# Accesses the class variable x through object p2.
# Output: 5

print(p3.x)  
# Accesses the class variable x through object p3.
# Output: 5
