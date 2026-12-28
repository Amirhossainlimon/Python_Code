# Find the first digit using while loop
num = int(input("Enter an Integer Number: "))

while num >= 10:
    num = num // 10

print("The first digit of the given number is:", num)


# Short version to find the first digit
num = int(input("Enter an Integer Number: "))
print("The first digit is:", int(str(abs(num))[0]))


# Find the last digit using modulus operator
i = int(input("Enter an Integer Number: "))
print("The last digit of the given number is:", abs(i) % 10)


# Use of abs() function to find the absolute value
print("abs(-25):", abs(-25))
print("abs(-5.75):", abs(-5.75))


# abs() does not change the data type of the number
print("Type of abs(-25):", type(abs(-25)))
print("Type of abs(-5.75):", type(abs(-5.75)))
