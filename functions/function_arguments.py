def my_function(name): # name is a parameter
  print("Hello", name)

my_function("Emil") # "Emil" is an argument



def greet(name="Guest"):  
    # This function has a default parameter.
    # If no argument is provided, "Guest" will be used.
    
    print("Welcome,", name)  
    # Prints a greeting message.


greet("Daniyar")  
# Calls the function with a positional argument.

greet()  
# Calls the function without an argument.
# The default value "Guest" is used.



def my_function(a, b, /, *, c, d):
    # This creates a function named my_function.
    
    # a and b are POSITIONAL-ONLY arguments because of the "/" symbol.
    # This means they must be passed without using their parameter names.
    # Example: my_function(5, 10, c=15, d=20)
    # Not allowed: my_function(a=5, b=10, c=15, d=20)
    
    # The "*" symbol means that all parameters after it are KEYWORD-ONLY arguments.
    # So c and d must be passed using their names.
    # Not allowed: my_function(5, 10, 15, 20)
    # Correct: my_function(5, 10, c=15, d=20)
    
    return a + b + c + d
    # The function returns the sum of all four arguments.


result = my_function(5, 10, c = 15, d = 20)
# Calls the function.
# 5 and 10 are passed as positional-only arguments (a and b).
# c and d are passed as keyword-only arguments.

print(result)
# Prints the returned result (50).

