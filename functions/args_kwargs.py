def my_function(*args):
    # This creates a function named my_function.
    # The *args syntax allows the function to accept any number 
    # of positional arguments.
    # All passed arguments are collected into a TUPLE named args.
    # A tuple is an ordered, immutable collection.
    
    print("Type:", type(args))
    # Prints the data type of args.
    # It will always be <class 'tuple'> when using *args.
    
    print("First argument:", args[0])
    # Accesses the first element in the tuple.
    # Indexing starts from 0.
    
    print("Second argument:", args[1])
    # Accesses the second element in the tuple.
    
    print("All arguments:", args)
    # Prints the entire tuple containing all arguments.


my_function("Emil", "Tobias", "Linus")
# Calls the function with three positional arguments.
# These values are stored inside the tuple:
# args = ("Emil", "Tobias", "Linus")



def find_average(*numbers):
    """
    Calculates the average of any amount of numbers.
    
    *numbers allows unlimited positional arguments.
    """
    
    total = sum(numbers)        # sum of all numbers
    count = len(numbers)        # how many numbers
    
    if count == 0:
        return 0
    
    return total / count


print(find_average(10, 20, 30))
print(find_average(5, 15))



def my_function(username, **details):
    # This creates a function named my_function.
    
    # username is a normal positional or keyword argument.
    
    # **details allows the function to accept any number of 
    # keyword arguments after the first argument.
    # All keyword arguments are collected into a DICTIONARY named details.
    
    print("Username:", username)
    # Prints the username passed to the function.
    
    print("Additional details:")
    # Prints a heading for the extra keyword arguments.
    
    for key, value in details.items():
        # Loops through all items in the details dictionary.
        # key = argument name (e.g., "age", "city", "hobby")
        # value = argument value (e.g., 25, "Oslo", "coding")
        
        print(" ", key + ":", value)
        # Prints each key-value pair in a readable format.


my_function("emil123", age=25, city="Oslo", hobby="coding")
# Calls the function:
# "emil123" is passed as username.
# age, city, hobby are keyword arguments collected in **details dictionary.
# Inside the function:
# details = {"age": 25, "city": "Oslo", "hobby": "coding"}



def print_student(**info):  
    # **info allows the function to accept any number of keyword arguments.
    # All keyword arguments are stored inside a dictionary called info.
    
    for key, value in info.items():  
        # Loops through the dictionary.
        
        print(key, ":", value)  
        # Prints each key-value pair.


print_student(name="Daniyar", course=1, uni="KBTU")  
# Calls the function with keyword arguments.