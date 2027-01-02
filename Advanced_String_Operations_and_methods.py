#---------Advanced String Operations and Methods in Python-------------

name = "Limon"

#---------String Indexing and Slicing-------------

#1. Accessing characters using positive indexing.
print(name[0]) # Returns the first character of the string.
print(name[1]) # Returns the second character of the string.
print(name[4]) # Returns the last character of the string.

#2. Accessing characters using negative indexing.
print(name[-1]) # Returns the last character of the string.
print(name[-2]) # Returns the second last character of the string.

#3. String slicing.
print(name[0:3]) # Extracts characters from index 0 to index 2.
print(name[1:]) # Extracts characters from index 1 to the end.
print(name[:3]) # Extracts characters from the beginning to index 2.

#4. Using step in slicing.
print(name[::2]) # Returns every second character from the string.
print(name[::-1]) # Reverses the string.

print()

#---------String Concatenation and Repetition-------------

#5. String concatenation using the + operator.
first_name = "Amir"
last_name = "Limon"
print(first_name + " " + last_name) # Joins two strings together.

#6. String repetition using the * operator.
print("Python " * 3) # Repeats the string three times.

#7. Using the += operator.
message = "Hello"
message += " Python"
print(message) # Appends another string to the existing variable by creating a new string.

print()

#---------Case Conversion Methods-------------

text = "hello python programming"

#8. capitalize() - Converts the first character to uppercase.
print(text.capitalize())

#9. title() - Converts the first character of each word to uppercase.
print(text.title())

#10. swapcase() - Converts uppercase characters to lowercase and vice versa.
print(text.swapcase())

#11. casefold() - Converts a string for case-insensitive comparison.
text1 = "PYTHON"
text2 = "python"
print(text1.casefold() == text2.casefold())

print()

#---------Search and Checking Methods-------------

text = "Python is easy. Python is powerful."

#12. index() - Returns the index of the first occurrence of a substring. Raises ValueError if not found.
print(name.index("mon"))

#13. rfind() - Returns the index of the last occurrence of a substring. Returns -1 if not found.
print(text.rfind("Python"))

#14. rindex() - Returns the index of the last occurrence of a substring. Raises ValueError if not found.
print(text.rindex("Python"))

#15. startswith() - Checks whether a string starts with a specified substring.
print(name.startswith("Li"))

#16. endswith() - Checks whether a string ends with a specified substring.
print(name.endswith("on"))

print()

#---------String Validation Methods-------------

#17. isalpha() - Checks whether all characters are alphabetic.
print("Python".isalpha())

#18. isdigit() - Checks whether all characters are digits.
print("12345".isdigit())

#19. isalnum() - Checks whether all characters are letters or numbers.
print("Python123".isalnum())

#20. isspace() - Checks whether all characters are whitespace.
print("   ".isspace())

#21. islower() - Checks whether all cased characters are lowercase.
print("python".islower())

#22. isupper() - Checks whether all cased characters are uppercase.
print("PYTHON".isupper())

#23. istitle() - Checks whether a string follows title case.
print("Hello Python".istitle())

#24. isdecimal() - Checks whether all characters are decimal digits.
print("12345".isdecimal())

#25. isnumeric() - Checks whether all characters are numeric.
print("12345".isnumeric())

#26. isidentifier() - Checks whether a string is a valid Python identifier.
print("user_name".isidentifier())

#27. isascii() - Checks whether all characters belong to ASCII.
print("Python".isascii())

#28. isprintable() - Checks whether all characters are printable.
print("Hello Python".isprintable())

print()

#---------Removing and Cleaning Methods-------------

text = "   Hello Python   "

#29. strip() - Removes whitespace from both ends of a string.
print(text.strip())

#30. lstrip() - Removes whitespace from the left side of a string.
print(text.lstrip())

#31. rstrip() - Removes whitespace from the right side of a string.
print(text.rstrip())

#32. removeprefix() - Removes a specified prefix from the beginning of a string.
text = "Python_Programming"
print(text.removeprefix("Python_"))

#33. removesuffix() - Removes a specified suffix from the end of a string.
text = "programming.py"
print(text.removesuffix(".py"))

print()

#---------Translation Methods-------------

#34. maketrans() - Creates a translation table for character replacement.
table = str.maketrans("ae", "12")

#35. translate() - Replaces characters using a translation table.
text = "apple"
print(text.translate(table))

#36. Removing multiple characters using maketrans() and translate().
table = str.maketrans("", "", "aeiou")
print("programming".translate(table))

print()

#---------Splitting and Joining Methods-------------

#37. split() - Splits a string into a list.
text = "Python Java Flutter"
print(text.split())

#38. split() with a separator.
text = "Apple,Banana,Mango"
print(text.split(","))

#39. rsplit() - Splits a string from the right side.
text = "one-two-three"
print(text.rsplit("-", 1))

#40. splitlines() - Splits a string at line boundaries.
text = "Hello\nPython\nProgramming"
print(text.splitlines())

#41. join() - Joins multiple strings using a specified separator.
words = ["I", "Love", "Python"]
print(" ".join(words))

#42. partition() - Splits a string into three parts using the first occurrence of a separator.
text = "Python is powerful"
print(text.partition("is"))

#43. rpartition() - Splits a string into three parts using the last occurrence of a separator.
text = "one-two-three"
print(text.rpartition("-"))

print()

#---------String Alignment and Formatting Methods-------------

#44. center() - Centers a string within a specified width.
text = "Python"
print(text.center(20, "-"))

#45. ljust() - Aligns a string to the left within a specified width.
print(text.ljust(15, "-"))

#46. rjust() - Aligns a string to the right within a specified width.
print(text.rjust(15, "-"))

#47. zfill() - Adds zeros to the beginning of a string.
number = "25"
print(number.zfill(5))

#48. format() - Formats a string using placeholders.
print("My name is {} and I am {} years old.".format("Limon", 22))

#49. format_map() - Formats a string using a dictionary.
person = {"name": "Limon", "age": 22}
print("Name: {name}, Age: {age}".format_map(person))

#50. expandtabs() - Replaces tab characters with spaces.
text = "Hello\tPython"
print(text.expandtabs(4))

print()

#---------Built-in Functions with Strings-------------

text = "Python"

#51. len() - Returns the total number of characters in a string.
print(len(text))

#52. max() - Returns the character with the highest Unicode value.
print(max(text))

#53. min() - Returns the character with the lowest Unicode value.
print(min(text))

#54. sorted() - Returns the sorted characters as a list.
print(sorted(text))

#55. reversed() - Returns a reverse iterator of the string.
print("".join(reversed(text)))

#56. enumerate() - Returns the index and character together.
for index, character in enumerate(text, start=1):
    print(index, character)

#57. ord() - Returns the Unicode code point of a character.
print(ord("A"))

#58. chr() - Returns a character from a Unicode code point.
print(chr(65))

#59. str() - Converts another data type into a string.
number = 100
print(str(number))

print()

#---------String Formatting Using f-Strings-------------

#60. Basic f-string formatting.
name = "Limon"
age = 22
print(f"My name is {name} and I am {age} years old.")

#61. Using expressions inside f-strings.
a = 10
b = 20
print(f"Sum = {a + b}")

#62. Formatting decimal numbers.
price = 99.5678
print(f"Price: {price:.2f}")

#63. Formatting numbers with thousands separators.
amount = 1000000
print(f"Amount: {amount:,}")

#64. Formatting percentages.
percentage = 0.85
print(f"Result: {percentage:.0%}")

print()

#---------Escape Characters and Raw Strings-------------

#65. \n - Inserts a new line.
print("Hello\nPython")

#66. \t - Inserts a tab space.
print("Hello\tPython")

#67. \\ - Inserts a backslash.
print("C:\\Python\\Projects")

#68. \" - Inserts a double quotation mark.
print("My name is \"Limon\"")

#69. Raw string - Treats backslashes literally.
path = r"C:\Users\Limon\Documents"
print(path)

print()

#---------String Encoding and Decoding-------------

#70. encode() - Converts a string into bytes.
text = "Hello Python"
encoded_text = text.encode("utf-8")
print(encoded_text)
print(type(encoded_text))

#71. decode() - Converts bytes back into a string.
decoded_text = encoded_text.decode("utf-8")
print(decoded_text)
print(type(decoded_text))

print()

#---------String Comparison Operations-------------

#72. Equality comparison - Checks whether two strings are equal.
print("Python" == "Python")

#73. Inequality comparison - Checks whether two strings are different.
print("Python" != "Java")

#74. Greater than comparison - Compares strings lexicographically.
print("Python" > "Java")

#75. Less than comparison - Compares strings lexicographically.
print("Apple" < "Banana")

#76. Case-insensitive comparison.
text1 = "PYTHON"
text2 = "python"
print(text1.lower() == text2.lower())

print()

#---------String Iteration-------------

#77. Iterating through each character using a for loop.
name = "Limon"
for character in name:
    print(character)

#78. Iterating through a string using range() and len().
for index in range(len(name)):
    print(index, name[index])

#79. Iterating through a string using enumerate().
for index, character in enumerate(name):
    print(f"Index: {index}, Character: {character}")

print()

#---------String Immutability-------------

#80. Strings are immutable in Python.
name = "Limon"

# name[0] = "A"  # This raises a TypeError because strings are immutable.

# Creating a new string instead of modifying the original string.
name = "A" + name[1:]
print(name)

print()

#---------Practical String Operations-------------

#81. Removing extra spaces from user input.
username = input("Enter your name: ").strip()
print(username)

#82. Converting an email address to lowercase.
email = "USER@GMAIL.COM"
print(email.lower())

#83. Checking the email domain.
email = "user@gmail.com"
print(email.endswith("@gmail.com"))

#84. Extracting a file extension.
filename = "project.py"
extension = filename.rsplit(".", 1)[-1]
print(extension)

#85. Reversing a word.
word = "Python"
print(word[::-1])

#86. Checking whether a word is a palindrome.
word = "madam"
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

#87. Counting vowels in a string.
text = "programming"
vowels = "aeiou"
count = 0

for character in text:
    if character in vowels:
        count += 1

print("Total vowels:", count)

#88. Removing duplicate characters from a string while preserving order.
text = "programming"
result = ""

for character in text:
    if character not in result:
        result += character

print(result)

#89. Counting words in a sentence.
sentence = "Python is easy to learn"
words = sentence.split()
print("Total words:", len(words))

#90. Capitalizing each word in a sentence.
sentence = "hello world python"
print(sentence.title())

#91. Replacing multiple spaces with a single space.
sentence = "Hello    Python     World"
print(" ".join(sentence.split()))

print()

#---------Regular Expressions (re Module)-------------

import re

#92. findall() - Finds all matches of a pattern in a string.
text = "My phone number is 01712345678"
print(re.findall(r"\d+", text))

#93. search() - Searches for the first match of a pattern.
text = "Python is powerful"
result = re.search(r"Python", text)
print(result.group() if result else "Not Found")

#94. sub() - Replaces matched patterns with another string.
text = "My number is 12345"
print(re.sub(r"\d", "*", text))

#95. split() - Splits a string using a regular expression pattern.
text = "Apple,Banana;Mango Orange"
print(re.split(r"[,; ]", text))

#96. match() - Checks whether a pattern matches at the beginning of a string.
text = "Python Programming"
print(re.match(r"Python", text))

#97. fullmatch() - Checks whether the entire string matches a pattern.
print(re.fullmatch(r"\d+", "12345"))
