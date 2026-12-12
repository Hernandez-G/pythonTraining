# Importing Built-in Modules in Pythong
# MATH - contains functions to solve complex mathematical operations
# RANDOM- generates random numbers
# RE (REGULAR EXPRESSIONS)
# DATETIME - use when working with dates and times

# Importing a Modules
# use the import statement then use the name of the module you are going to use
import math

# use a function from the modules; use dot notation
print(math.sqrt(36))

# Importing a module using an alias
# using AS in the import statement
import math as m
print(m.sqrt(36))

# Import Module Elements (not entire library)
# starts with FROM then the MODULE NAME followed by IMPORT FUNCTION/CLASS1, FUNCTION/CLASS2
# Assigning Aliases
# FROM MODULE_NAME IMPORT NAME1 AS ALIAS1, NAME2 AS ALIAS2
# 
# EXAMPLE
from math import radians, sin, cos

angle_degrees = 40
angle_radians = radians(angle_degrees)

sine_value = sin(angle_radians)
cos_value = cos(angle_radians)

print(sine_value)
print(cos_value)

# datetime documentation: https://docs.python.org/3/library/datetime.html

# the id __name__ == '__main__' Idiom
# __name__ - built in function