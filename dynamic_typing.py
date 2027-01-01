
# ============================================
# Python Dynamic Typing & Type Hints
# ============================================

# 1. Without Explicit Data Type Declaration

name = "Amir"
age = 22
price = 99.50
is_student = True

print("1. WITHOUT TYPE DECLARATION")

print(name, type(name))
print(age, type(age))
print(price, type(price))
print(is_student, type(is_student))


# 2. With Type Hints

name: str = "Amir"
age: int = 22
price: float = 99.50
is_student: bool = True

print("\n2. WITH TYPE HINTS")

print(name, type(name))
print(age, type(age))
print(price, type(price))
print(is_student, type(is_student))


# 3. Type Hint Does Not Enforce Data Type

age: int = "Twenty"

print("\n3. TYPE HINT WITHOUT ENFORCEMENT")

print("Age:", age)
print("Actual Type:", type(age))


# 4. Dynamic Type Changing

x = 10
print("\n4. DYNAMIC TYPE CHANGING")

print(x, type(x))

x = "Hello"
print(x, type(x))

x = 10.50
print(x, type(x))


# 5. Type Hint Mismatch Example

number: int = 100
number = "Python"

print("\n5. TYPE HINT MISMATCH")

print("Value:", number)
print("Actual Type:", type(number))


# ============================================
# IMPORTANT NOTES
# ============================================

# 1. Python is a Dynamically Typed Language.
# 2. Explicit Data Type Declaration is not required.
# 3. Python automatically detects the data type.
# 4. Type Hints are optional.
# 5. Type Hints do not enforce types at runtime.
# 6. type() checks the actual data type.
# 7. MyPy can detect type mismatches.
