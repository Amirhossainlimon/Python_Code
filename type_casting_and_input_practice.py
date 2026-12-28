# Type Casting and Input Practice

# 1. String to Integer
print(int('40'))
# Output: 40
# Correct: String '40' successfully converts to Integer.


# 2. String to Integer (Error)
try:
    print(int('4.5'))
except ValueError:
    print("ValueError: Cannot convert '4.5' to Integer")

# Output: ValueError
# Wrong: '4.5' is a decimal string, not a valid integer string.


# 3. String to Float
print(float('4.5'))
# Output: 4.5
# Correct: String '4.5' successfully converts to Float.


# 4. Float to Integer
print(int(4.5))
# Output: 4
# Correct: Decimal part is removed (not rounded).


# 5. String to Float (Error)
try:
    print(float('abc'))
except ValueError:
    print("ValueError: Cannot convert 'abc' to Float")

# Output: ValueError
# Wrong: 'abc' is not a numeric value.



# Taking Input (String Concatenation)

a = input('First: ')
b = input('Second: ')
print(a + b)

# Input:
# First: 5
# Second: 7

# Output: 57
# Reason: input() takes values as String by default.
# String + String = Concatenation (joins together).



# Taking Input (Integer Addition)

a = int(input('First: '))
b = int(input('Second: '))

print(a + b)

# Input:
# First: 5
# Second: 7

# Output: 12
# Reason: int() converts String into Integer.
# Integer + Integer = Addition.
