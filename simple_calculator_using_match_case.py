
# Take input from user
num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))

# Display available operations
print("\nChoose an Operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter Your Choice: ")

# Match-Case Statement
match choice:

    case "1":
        print("Result:", num1 + num2)

    case "2":
        print("Result:", num1 - num2)

    case "3":
        print("Result:", num1 * num2)

    case "4":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot Divide by Zero!")

    # Default Case
    case _:
        print("Invalid Choice!")

print("Calculator Finished!")