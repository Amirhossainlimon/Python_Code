# Using Break Statement

print("Using Break Statement")

for i in range(1, 11):

    if i == 5:
        break

    print(i)


print()


# Using Continue Statement

print("Using Continue Statement")

for i in range(1, 11):

    if i == 5:
        continue

    print(i)


print()


# Using Continue to Print Even Numbers

print("Print Only Even Numbers")

for i in range(1, 11):

    if i % 2 != 0:
        continue

    print(i)


print()


# Using Break to Find a Number

print("Find Number 7")

for i in range(1, 11):

    if i == 7:
        print("7 Found!")
        break

    print(i)


print()


# Using Break and Continue Together

print("Using Break and Continue Together")

for i in range(1, 11):

    if i == 3:
        continue #if found 3 then skip only that iteration and continue with next iteration 

    if i == 8:
        break  #if found 8 then break the loop

    print(i)


print("Loop Completed!")