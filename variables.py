"""
Variables
Variables are containers for storing data values.
"""

number = 10          # An integer variable
name = 'francisco'  # A string variable

print(number) # 10
print(name)   # francisco


# Casting in variables

number_string = str(number)  # Convert integer to string
print(number_string)  # '10'

# Other casting examples

number1 = int("10")  # Convert string to integer
number2 = float("10.5")  # Convert string to float
number3 = str(10.5)  # Convert float to string

print(number1)  # 10
print(number2)  # 10.5
print(number3)  # '10.5'

is_number = bool("True")  # Convert string to boolean
print(is_number)  # True

# Type of variables
print(type(number))        # <class 'int'>
print(type(name))          # <class 'str'>

"""
Single or Double Quotes?
String variables can be declared either by using single or double quotes:
""" 
"""
Single or Double Quotes?
String variables can be declared either by using single or double quotes:
"""
new_name = 'Francisco joaquim'
old_name = "Bernado"

print(new_name)  # Francisco joaquim
print(old_name)  # Bernado