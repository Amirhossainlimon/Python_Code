

# Mutable vs Immutable in Python

# Mutable means Changeable
# Immutable means Unchangeable

# Variable and Object are not the same thing.
# A Variable stores a Reference to an Object.


# --------------------------------------------------
# 1. Immutable Example (String)
# --------------------------------------------------

name = "Amir"

print("Original Name:", name)

# Trying to change a character directly
# name[0] = "L"  # TypeError

# String cannot be modified directly.
# But we can create a new String.

name = "Limon"

print("Updated Name:", name)

# Here:
# Old String Object = "Amir"
# New String Object = "Limon"
# Variable 'name' now references the new Object.


# --------------------------------------------------
# 2. Changing a Specific Character in String
# --------------------------------------------------

name = "Amir"

# String Slicing + Concatenation
name = "L" + name[1:]

print("Modified Result:", name)

# Output: Lmir

# Explanation:
# name[1:] takes "mir"
# "L" + "mir" creates a new String "Lmir"
# Original String is not modified.


# --------------------------------------------------
# 3. String Methods Return New Strings
# --------------------------------------------------

name = "amir hossain"

# Convert to Uppercase
upper_name = name.upper()

# Convert to Lowercase
lower_name = name.lower()

# Replace a Word
new_name = name.replace("amir", "limon")

print("Original:", name)
print("Uppercase:", upper_name)
print("Lowercase:", lower_name)
print("Replaced:", new_name)

# Important:
# upper(), lower(), replace() do not modify
# the original String.
# They return new String Objects.


# --------------------------------------------------
# 4. Mutable Example (List)
# --------------------------------------------------

numbers = [10, 20, 30]

print("Original List:", numbers)

# Changing the first element directly
numbers[0] = 100

print("Updated List:", numbers)

# Here:
# The existing List Object is modified.
# No new List is required.


# --------------------------------------------------
# 5. Variable Reference Example (Immutable)
# --------------------------------------------------

a = "Python"

b = a

b = "Java"

print("Value of a:", a)
print("Value of b:", b)

# Output:
# Python
# Java

# Explanation:
# Initially, a and b reference the same String.
# After b = "Java", b references a new String.
# The original String remains unchanged.


# --------------------------------------------------
# 6. Variable Reference Example (Mutable)
# --------------------------------------------------

a = [10, 20, 30]

b = a

b[0] = 100

print("Value of a:", a)
print("Value of b:", b)

# Output:
# [100, 20, 30]
# [100, 20, 30]

# Explanation:
# Both a and b reference the same List Object.
# Changing the List through b also affects a.


# --------------------------------------------------
# 7. Checking Object Identity using id()
# --------------------------------------------------

name = "Amir"

print("Before:", id(name))

name = "Limon"

print("After:", id(name))

# id() returns the identity of an Object.
# Reassignment changes the reference.
# Different Objects can have different identities.
# However, Python may reuse some Object identities.


# --------------------------------------------------
# 8. Mutable and Immutable Data Types
# --------------------------------------------------

# Mutable:
# List, Dictionary, Set

# Immutable:
# String, Tuple, Integer, Float,
# Boolean, Frozenset


# --------------------------------------------------
# Final Notes
# --------------------------------------------------

# Mutable:
# Existing Object can be modified directly.

# Immutable:
# Existing Object cannot be modified directly.
# A new Object is created when a different value
# is assigned.

# Variable Name != Object
# Assignment != Modification
# Reassignment changes the Variable's Reference.

# Golden Rule:
# Immutable does not mean that a Variable's value
# can never change.
# It means the Object itself cannot be modified.
