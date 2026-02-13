class Mother:
    def skills(self):
        # Method representing a skill from Mother
        print("Cooking")

class Father:
    def skills(self):
        # Method representing a skill from Father
        print("Programming")

class Child(Mother, Father):
    # Child inherits from both Mother and Father
    pass  # Inherits all methods from both parents

child1 = Child()  
# Create an object child1 of class Child

child1.skills()  
# Calls the skills() method
# Since both parents have skills(), Python uses the first parent (Mother)
# Output: Cooking
