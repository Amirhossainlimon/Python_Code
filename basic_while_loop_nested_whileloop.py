#Basic While Loop

print("Print numbers from 1 to 10")

i = 1

while i <= 10:
    print(i)
    i += 1


print()

print("Print numbers from 10 to 1")

i = 10

while i >= 1:
    print(i)
    i -= 1


print()

#Using if else statement in while loop

print("Print Even and Odd numbers from 1 to 10")

i = 1

while i <= 10:

    if i % 2 == 0:
        print(i, "is Even")

    else:
        print(i, "is Odd")

    i += 1


print()

#Sum using While Loop

print("Calculate sum from 1 to 10")

i = 1
total = 0

while i <= 10:
    total += i
    i += 1

print("Total Sum:", total)


print()

#Nested While Loop

print("Uses of Nested While Loop")

i = 1

while i <= 5:

    j = 1

    while j <= i:
        print("*", end=" ")

        j += 1

    print()

    i += 1


print()

#Using Break Statement

print("Stop loop when number reaches 5")

i = 1

while i <= 10:

    if i == 5:
        break

    print(i)

    i += 1


print()

#Using Continue Statement

print("Skip number 5")

i = 0

while i < 10:

    i += 1

    if i == 5:
        continue

    print(i)


print()

#Using While Loop with Else

print("While Loop with Else")

i = 1

while i <= 5:
    print(i)
    i += 1

else:
    print("Loop Completed!")


print()

#Multiplication Table

print("Multiplication Table")

num = int(input("Enter a Number: "))

i = 1

while i <= 10:
    print(num, "x", i, "=", num * i)
    i += 1