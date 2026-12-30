#              PYTHON OPERATORS - MASTER NOTES

# Level       : Beginner to Advanced
# Language    : Python
# Purpose     : Complete Operator Reference
#
# OPERATOR CATEGORIES:
# 1. Arithmetic Operators
# 2. Comparison Operators
# 3. Assignment Operators
# 4. Logical Operators
# 5. Bitwise Operators
# 6. Membership Operators
# 7. Identity Operators


# 1. ARITHMETIC OPERATORS


"""
Arithmetic Operators are used to perform mathematical
calculations.

Operators:
+   Addition
-   Subtraction
*   Multiplication
/   Division
//  Floor Division
%   Modulus
**  Exponentiation
"""

print("\n========== 1. ARITHMETIC OPERATORS ==========")

a = 10
b = 3

print("Addition:", a + b)
# 10 + 3 = 13

print("Subtraction:", a - b)
# 10 - 3 = 7

print("Multiplication:", a * b)
# 10 * 3 = 30

print("Division:", a / b)
# 10 / 3 = 3.333...
# / always returns a float result.

print("Floor Division:", a // b)
# 10 // 3 = 3
# Returns the floor of the division result.
# It is not simply decimal truncation.
# Example: -10 // 3 = -4

print("Modulus:", a % b)
# 10 % 3 = 1
# Returns the remainder.

print("Exponentiation:", a ** b)
# 10 ** 3 = 1000
# Calculates power.

# Practical Example: Even / Odd Check

num = 10

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 2. COMPARISON OPERATORS


"""
Comparison Operators compare two values.

They return Boolean results:
True or False.

Operators:
==  Equal
!=  Not Equal
>   Greater Than
<   Less Than
>=  Greater Than or Equal
<=  Less Than or Equal
"""

print("\n========== 2. COMPARISON OPERATORS ==========")

a = 10
b = 5

print("Equal:", a == b)
# False: 10 is not equal to 5.

print("Not Equal:", a != b)
# True: 10 is different from 5.

print("Greater Than:", a > b)
# True: 10 is greater than 5.

print("Less Than:", a < b)
# False: 10 is not smaller than 5.

print("Greater or Equal:", a >= 10)
# True: 10 is equal to 10.

print("Less or Equal:", b <= 10)
# True: 5 is smaller than 10.

# Practical Example: Age Verification

age = 20

if age >= 18:
    print("You are eligible.")
else:
    print("You are not eligible.")



# 3. ASSIGNMENT OPERATORS

"""
Assignment Operators assign or update variable values.

Operators:
=    Assignment
+=   Addition Assignment
-=   Subtraction Assignment
*=   Multiplication Assignment
/=   Division Assignment
//=  Floor Division Assignment
%=   Modulus Assignment
**=  Exponentiation Assignment
&=   Bitwise AND Assignment
|=   Bitwise OR Assignment
^=   Bitwise XOR Assignment
>>=  Right Shift Assignment
<<=  Left Shift Assignment

:=   Assignment Expression (Walrus Operator)
"""

print("\n========== 3. ASSIGNMENT OPERATORS ==========")

# Basic Assignment

x = 10
print("Assignment (=):", x)


# Addition Assignment

x = 10
x += 5
print("Addition Assignment (+=):", x)
# Equivalent to x = x + 5


# Subtraction Assignment

x = 10
x -= 5
print("Subtraction Assignment (-=):", x)
# Equivalent to x = x - 5


# Multiplication Assignment

x = 10
x *= 5
print("Multiplication Assignment (*=):", x)
# Equivalent to x = x * 5


# Division Assignment

x = 10
x /= 5
print("Division Assignment (/=):", x)
# Equivalent to x = x / 5


# Floor Division Assignment

x = 10
x //= 3
print("Floor Division Assignment (//=):", x)
# Equivalent to x = x // 3


# Modulus Assignment

x = 10
x %= 3
print("Modulus Assignment (%=):", x)
# Equivalent to x = x % 3


# Exponentiation Assignment

x = 10
x **= 2
print("Exponentiation Assignment (**=):", x)
# Equivalent to x = x ** 2


# Bitwise AND Assignment

x = 10
x &= 5
print("Bitwise AND Assignment (&=):", x)


# Bitwise OR Assignment

x = 10
x |= 5
print("Bitwise OR Assignment (|=):", x)


# Bitwise XOR Assignment

x = 10
x ^= 5
print("Bitwise XOR Assignment (^=):", x)


# Right Shift Assignment

x = 10
x >>= 1
print("Right Shift Assignment (>>=):", x)


# Left Shift Assignment

x = 10
x <<= 1
print("Left Shift Assignment (<<=):", x)


# Walrus Operator (:=)

"""
Walrus Operator assigns a value inside an expression.

Python 3.8+ required.

Unlike normal assignment, it can be used inside
conditions and expressions.
"""

if (n := len("Python")) > 5:
    print("Walrus Operator:", n)



# 4. LOGICAL OPERATORS


"""
Logical Operators combine multiple conditions.

and : Both conditions must be True.
or  : At least one condition must be True.
not : Reverses the truth value.

Important:
and and or use short-circuit evaluation.
"""

print("\n========== 4. LOGICAL OPERATORS ==========")

a = 10
b = 20

# Logical AND

print("AND:", a > 5 and b > 10)
# True: Both conditions are True.


# Logical OR

print("OR:", a > 15 or b > 10)
# True: One condition is True.


# Logical NOT

print("NOT:", not (a > 5))
# False: Reverses True into False.


# Practical Example: Login Verification

username = "admin"
password = "12345"

if username == "admin" and password == "12345":
    print("Login Successful")
else:
    print("Invalid Credentials")



# 5. BITWISE OPERATORS

"""
Bitwise Operators perform operations on binary bits.

Operators:
&   Bitwise AND
|   Bitwise OR
^   Bitwise XOR
~   Bitwise NOT
<<  Left Shift
>>  Right Shift
"""

print("\n========== 5. BITWISE OPERATORS ==========")

a = 5
b = 3

"""
Binary representation:

5 = 101
3 = 011
"""

# Bitwise AND (&)

print("Bitwise AND:", a & b)
# 101 & 011 = 001
# Result: 1
# Both bits must be 1.


# Bitwise OR (|)

print("Bitwise OR:", a | b)
# 101 | 011 = 111
# Result: 7
# At least one bit must be 1.


# Bitwise XOR (^)

print("Bitwise XOR:", a ^ b)
# 101 ^ 011 = 110
# Result: 6
# Different bits produce 1.


# Bitwise NOT (~)

print("Bitwise NOT:", ~a)
# ~5 = -6
# Python uses signed integer representation.
# Mathematically: ~x = -(x + 1)


# Left Shift (<<)

print("Left Shift:", a << 1)
# 101 becomes 1010
# Result: 10


# Right Shift (>>)

print("Right Shift:", a >> 1)
# 101 becomes 10
# Result: 2



# 6. MEMBERSHIP OPERATORS


"""
Membership Operators check whether an element exists
inside a sequence or collection.

Operators:
in      Element exists.
not in  Element does not exist.

Commonly used with:
String, List, Tuple, Set and Dictionary.
"""

print("\n========== 6. MEMBERSHIP OPERATORS ==========")

fruits = ["Apple", "Mango", "Banana"]

# Membership Operator (in)

print("Mango exists:", "Mango" in fruits)
# True: Mango exists in the list.


# Membership Operator (not in)

print("Orange missing:", "Orange" not in fruits)
# True: Orange does not exist in the list.


# Membership in String

text = "Python Programming"

print("Py exists:", "Py" in text)
# True: Py is present in the string.


# Membership in Tuple

numbers = (10, 20, 30)

print("20 exists:", 20 in numbers)
# True


# Membership in Set

unique_numbers = {1, 2, 3}

print("4 missing:", 4 not in unique_numbers)
# True


# Membership in Dictionary

student = {
    "name": "Amir",
    "age": 22
}

print("name exists:", "name" in student)
# True: Dictionary membership checks KEYS by default.

print("Amir exists as value:", "Amir" in student.values())
# True: Explicitly checking dictionary values.


# 7. IDENTITY OPERATORS

"""
Identity Operators check whether two variables
refer to the SAME object in memory.

Operators:
is      Same object.
is not  Different objects.

Important Difference:

== compares values.
is compares object identity.
"""

print("\n========== 7. IDENTITY OPERATORS ==========")

a = [10, 20]

b = a
# b references the same list object as a.

c = [10, 20]
# A completely separate list object is created.

# Identity Operator (is)

print("a is b:", a is b)
# True: Both reference the same object.


print("a is c:", a is c)
# False: Separate objects.


# Identity Operator (is not)

print("a is not c:", a is not c)
# True: They are different objects.


# Equality vs Identity

print("a == c:", a == c)
# True: Their values are equal.


print("a is c:", a is c)
# False: Their identities are different.


# Practical Example: None Checking

value = None

if value is None:
    print("Value is None")
# Best practice: Use 'is None' instead of '== None'.



# 8. ADDITIONAL CONCEPT: CHAINED COMPARISON

"""
Python supports chained comparisons.

Instead of:
age >= 18 and age <= 30

We can write:
18 <= age <= 30
"""

print("\n========== 8. CHAINED COMPARISON ==========")

age = 22

print("Age Range:", 18 <= age <= 30)
# True: Age is between 18 and 30 inclusive.



# 9. ADDITIONAL CONCEPT: OPERATOR PRECEDENCE


"""
Operator precedence determines which operator
Python evaluates first.

Simplified order from high to low:

1.  ()                 Parentheses
2.  **                 Exponentiation
3.  +x, -x, ~x         Unary operators
4.  *, /, //, %        Multiplication and Division
5.  +, -               Addition and Subtraction
6.  <<, >>             Bitwise Shifts
7.  &                  Bitwise AND
8.  ^                  Bitwise XOR
9.  |                  Bitwise OR
10. Comparisons        ==, !=, >, <, etc.
11. not                Logical NOT
12. and                Logical AND
13. or                 Logical OR
14. :=                 Assignment Expression

Use parentheses to make complex expressions readable.
"""

print("\n========== 9. OPERATOR PRECEDENCE ==========")

result = 10 + 5 * 2

print("Without Parentheses:", result)
# Result: 20
# Multiplication happens first.


result = (10 + 5) * 2

print("With Parentheses:", result)
# Result: 30
# Parentheses are evaluated first.



# 10. ADDITIONAL CONCEPT: SHORT-CIRCUIT EVALUATION


"""
Python's logical operators use short-circuit evaluation.

AND:
If the first condition is False,
the second condition is not evaluated.

OR:
If the first condition is True,
the second condition is not evaluated.
"""

print("\n========== 10. SHORT-CIRCUIT EVALUATION ==========")

# AND Example

print(False and (10 / 0 > 1))
# False
# No ZeroDivisionError because the second expression
# is never evaluated.


# OR Example

print(True or (10 / 0 > 1))
# True
# No ZeroDivisionError because the second expression
# is never evaluated.



#END OF MASTER NOTES


print(" ALL PYTHON OPERATORS EXECUTED SUCCESSFULLY")

