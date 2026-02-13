def say_hello():  
    # This creates a function named say_hello.
    # The function does not take any parameters.
    # When called, it prints a greeting message.
    
    print("Hello from a function")  
    # This line prints text to the screen.


say_hello()  
# This calls the function.
# To call a function, write its name followed by parentheses.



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



def calculate_area(length, width):
    """
    Calculates the area of a rectangle.
    
    Parameters:
    length (int or float): Length of rectangle
    width (int or float): Width of rectangle
    
    Returns:
    float: Area of rectangle
    """
    
    area = length * width  # multiply sides
    return area            # return result


# Calling the function
result = calculate_area(5, 3)
print("Area:", result)
