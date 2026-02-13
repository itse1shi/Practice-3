# Create a lambda function to add two numbers
add = lambda a, b: a + b  
# This creates a function 'add' that takes a and b and returns a + b

result = add(5, 10)  
# Calls the lambda function with arguments 5 and 10

print(result)  
# Output: 15



def myfunc(n):  
    # This creates a regular function named myfunc.
    # It takes one argument n.
    
    return lambda a: a * n  
    # The function returns a lambda function.
    # The lambda function takes one argument a and multiplies it by n.
    # This is an example of a closure: the lambda "remembers" the value of n
    # even after myfunc has finished executing.


mydoubler = myfunc(2)  
# Calls myfunc with n = 2.
# myfunc returns a lambda function: lambda a: a * 2
# This lambda is stored in the variable mydoubler.

mytripler = myfunc(3)  
# Calls myfunc with n = 3.
# myfunc returns a lambda function: lambda a: a * 3
# This lambda is stored in the variable mytripler.


print(mydoubler(11))  
# Calls the lambda function stored in mydoubler with a = 11
# Calculates 11 * 2 = 22
# Output: 22

print(mytripler(11))  
# Calls the lambda function stored in mytripler with a = 11
# Calculates 11 * 3 = 33
# Output: 33



# Regular function
def multiply(a, b):
    return a * b

print(multiply(3, 4))  # Output: 12

# Equivalent lambda function
mul = lambda a, b: a * b
print(mul(3, 4))       # Output: 12
