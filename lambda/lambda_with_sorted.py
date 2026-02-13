people = [("Alice", 25), ("Bob", 20), ("Charlie", 30)]

sorted_people = sorted(people, key=lambda x: x[1])  
# sorted() sorts a list of tuples by a key
# lambda x: x[1] tells Python to sort by the second item in each tuple (age)

print(sorted_people)  
# Output: [('Bob', 20), ('Alice', 25), ('Charlie', 30)]



students = [("Emil", 25), ("Tobias", 22), ("Linus", 28)]  
# This creates a list of tuples.
# Each tuple contains a student's name and age.

sorted_students = sorted(students, key=lambda x: x[1])  
# sorted() returns a new sorted list.
# key=lambda x: x[1] tells Python to sort by the second element of each tuple (the age).
# - For each tuple x in students, x[1] is accessed.
# - The list is sorted in ascending order by age.

print(sorted_students)  
# Prints the sorted list of students.
# Output: [('Tobias', 22), ('Emil', 25), ('Linus', 28)]
