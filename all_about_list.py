
# PYTHON LIST

# List can store different data types in a single list

my_list = ["Amir", 1, 2, 3, 4.50, "Hello"]

print(my_list)

# Accessing List Elements
print(my_list[0])  # Accessing the first element
print(my_list[1])  # Accessing the second element
print(my_list[-1]) # Accessing the last element

# IndexError: list index out of range
# print(my_list[6])  # Index 6 does not exist

print(my_list[0:4]) # Slicing the list

print()



# LIST SLICING

marks = [87, 64, 33, 95, 76]

# Slicing
print(marks[1:4])  # [64, 33, 95]

# Omitting Start Index
print(marks[:4])   # Same as marks[0:4]

# Omitting End Index
print(marks[1:])   # Same as marks[1:len(marks)]

# Negative Index Slicing
print(marks[-3:-1])  # [33, 95]

# Step Slicing
print(marks[::2])  # Get every second element

# Reverse Slicing
print(marks[::-1]) # Reverse the list using slicing

print()



# PART 01: LIST METHODS (11 METHODS)

# 1. append() - Add one item at the end
fruits = ["Apple", "Banana", "Mango"]
fruits.append("Orange")
print("append():", fruits)

# 2. insert() - Add item at a specific index
fruits.insert(1, "Pineapple")
print("insert():", fruits)

# 3. extend() - Add multiple items
fruits.extend(["Grapes", "Cherry"])
print("extend():", fruits)

# 4. remove() - Remove the first matching value
fruits.remove("Banana")
print("remove():", fruits)

# 5. pop() - Remove and return an item
removed_item = fruits.pop()
print("pop():", fruits)
print("Removed item:", removed_item)

# 6. clear() - Remove all items
temp_list = [10, 20, 30]
temp_list.clear()
print("clear():", temp_list)

# 7. index() - Find the index of a value
numbers = [10, 20, 30, 40]
print("index():", numbers.index(30))

# 8. count() - Count occurrences of a value
numbers = [10, 20, 10, 30, 10]
print("count():", numbers.count(10))

# 9. sort() - Sort items in ascending order
numbers = [50, 10, 40, 20, 30]
numbers.sort()
print("sort():", numbers)

# Sort in descending order
numbers.sort(reverse=True)
print("sort(reverse=True):", numbers)

# 10. reverse() - Reverse the current order
numbers.reverse()
print("reverse():", numbers)

# 11. copy() - Create a shallow copy
original = [10, 20, 30]
new_list = original.copy()
new_list.append(40)

print("Original List:", original)
print("Copied List:", new_list)

print()



# PART 02: BUILT-IN FUNCTIONS (14 FUNCTIONS)

numbers = [10, 20, 30, 40, 50]

# 1. len() - Count total items
print("len():", len(numbers))

# 2. max() - Find the largest value
print("max():", max(numbers))

# 3. min() - Find the smallest value
print("min():", min(numbers))

# 4. sum() - Calculate the total sum
print("sum():", sum(numbers))

# 5. sorted() - Return a new sorted list
numbers = [40, 10, 30, 20]
print("sorted():", sorted(numbers))
print("Original List:", numbers)

# 6. any() - True if at least one item is True
values = [False, False, True]
print("any():", any(values))

# 7. all() - True if every item is True
values = [True, True, True]
print("all():", all(values))

# 8. enumerate() - Get index and value together
fruits = ["Apple", "Banana", "Mango"]

for index, fruit in enumerate(fruits):
    print("enumerate():", index, fruit)

# 9. list() - Create or convert into a list
my_list = list("Python")
print("list():", my_list)

# 10. reversed() - Return a reverse iterator
numbers = [10, 20, 30, 40]
print("reversed():", list(reversed(numbers)))

# 11. iter() - Create an iterator
numbers = [10, 20, 30]
my_iterator = iter(numbers)
print("iter():", my_iterator)

# 12. next() - Get the next item from iterator
print("next():", next(my_iterator))
print("next():", next(my_iterator))
print("next():", next(my_iterator))

# 13. filter() - Filter items based on a condition
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("filter():", even_numbers)

# 14. map() - Apply a function to every item
numbers = [1, 2, 3, 4, 5]

squared_numbers = list(map(lambda x: x ** 2, numbers))
print("map():", squared_numbers)

