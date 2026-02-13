numbers = [10, 15, 20, 25, 30]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))  
# filter() keeps only elements where lambda returns True
# lambda x: x % 2 == 0 returns True for even numbers

print(even_numbers)  
# Output: [10, 20, 30]



numbers = [1, 2, 3, 4, 5, 6, 7, 8]  
# This creates a list of numbers from 1 to 8.

odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))  
# filter() applies a function to each item in the iterable (numbers).
# The function is a lambda: lambda x: x % 2 != 0
# - For each element x in numbers, it checks if x is odd (x % 2 != 0).
# - If the lambda returns True, the element is included in the new list.
# filter() returns a filter object, which is converted to a list using list().
# The resulting list of odd numbers is stored in odd_numbers.

print(odd_numbers)  
# Prints the new list containing only odd numbers.
# Output: [1, 3, 5, 7]
