# Nested If Statement Example

username = input("Enter Username: ")
password = input("Enter Password: ")

# First Condition: Check Username
if username == "admin":

    print("Username Matched!")

    # Nested If: Check Password
    if password == "12345":
        print("Login Successful!")
        print("Welcome Admin.")

    else:
        print("Incorrect Password!")

else:
    print("Username Not Found!")

print("Program Finished!")