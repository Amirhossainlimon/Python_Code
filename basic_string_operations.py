
#---------BAsic Operations on String in Python-------------
name="Limon"

print(name.upper()) # Here name prints in upper case but name is not changed.
print(name) # Here name is not changed because string is immutable in python. So, we have to assign it to a variable to change it.


print(name.find("mon"))

""" name.find("mon") It returns the index of the first occurrence of the substring "mon"
in the string "Limon".
If the substring is not found, it returns -1.
In this case, it will return 3 because "mon" starts at index 3 in "Limon".
"""


print() 

print("Before replacement: " +name) # Here it prints the original string "Limon".
print("After replacement: " + name.replace("Limon", "Amir Hossain Limon")) # Here it replaces "Limon" with "Amir Hossain Limon" and returns a new string "Amir Hossain Limon".

#Check for presence .
print("Limon" in name) # Here it checks if "Limon" is present in the string "name". It returns True because "Limon" is present in name.
print('S' in name) #False because "S" is not present in the string "name".


print() 

import keyword
#All Keywords in Python
print("All Keywords in Python:")
for index,word in enumerate(keyword.kwlist, start=1):
    print(index, word)

print()

print("Soft Keywords in Python:")
for index, word in enumerate(keyword.softkwlist, start=1):
  print(index, word)

print()

#using the count() method to count the occurrences of a substring in a string.
print(name.count("Limon")) # Counts the number of non-overlapping occurrences of the substring "Limon" in the string "name".
print(name.count("Limon", 0, 5)) # Counts the number of non-overlapping occurrences of the substring "Limon" in the slice of the string "name" from index 0 to 5.
print(name.count("m")) # Counts the number of non-overlapping occurrences of the substring "m" in the string "name".