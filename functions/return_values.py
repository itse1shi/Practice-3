def add_numbers(a, b):  
    # This creates a function named add_numbers.
    # It takes two positional arguments: a and b.
    
    result = a + b  
    # This adds the two numbers and stores the result in a variable.
    
    return result  
    # The return statement sends the result back to where the function was called.


sum_value = add_numbers(5, 3)  
# This calls the function and passes 5 and 3 as arguments.
# The returned value is stored in sum_value.

print(sum_value)  
# This prints the result (8).



def get_greeting():  
    # This creates a function named get_greeting.
    # The function does not take any parameters.
    # It will return a greeting message when called.
    
    return "Hello from a function"  
    # The return statement sends the string "Hello from a function" 
    # back to the place where the function was called.
    # After return, the function stops executing.


message = get_greeting()  
# Calls the function get_greeting().
# The returned value "Hello from a function" is stored in the variable message.


print(message)  
# Prints the value stored in message.
# Output: Hello from a function
