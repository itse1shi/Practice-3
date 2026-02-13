numbers = [1, 2, 3, 4, 5]

squared = list(map(lambda x: x ** 2, numbers))  
# map() applies the lambda function to each element of the list
# lambda x: x ** 2 returns the square of each number

print(squared)  
# Output: [1, 4, 9, 16, 25]



numbers = [1, 2, 3, 4, 5]  
# This creates a list of numbers from 1 to 5.

doubled = list(map(lambda x: x * 2, numbers))  
# map() applies a function to each item in the iterable (numbers).
# Here, the function is a lambda: lambda x: x * 2
# - For each element x in numbers, multiply x by 2.
# map() returns a map object, which is converted to a list using list().
# The result is stored in the variable doubled.

print(doubled)  
# Prints the new list after transformation.
# Output: [2, 4, 6, 8, 10]
