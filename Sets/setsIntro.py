# my_set = {1, 2, 3, 4, 5} 


# # my_set.add(6)
# my_set.remove(2)

# print(my_set)


# Comparing Sets
my_set = {1, 2, 3, 4, 5}
your_set = {2, 3, 4, 6}

print(your_set.issubset(my_set))
print(my_set.issuperset(your_set))
print(my_set.isdisjoint(your_set))

# Using Set Operators

# The Union Operator ( | ): returns a new set with all elements for the sets
print(my_set | your_set)
# The Intersection Operators ( & ): returns the elements that the sets have in common
print(my_set & your_set)
# The Difference Operator ( - ): returns a new set with elements of the first set that are NOT in the other sets. 
print(my_set - your_set)
# The Symmetric Difference Operator ( ^ ): returns a new set with the elements that are either in the first or the second set but not in both
# Returns {1, 5, 6} because {2,3, 4} are in both sets, 1, 5 are found in the first set and not the second set AND 6 is in the second set not in the first one. 
print(my_set ^ your_set) 

#  the -= operator: find the difference between the sets and updates the first set
my_set -= your_set
print(my_set)

# Checking if an Element is in a Set
# Using the in Operator: checks if an element is in a set or not -> returns boolean (T / F)

print(5 in my_set)