
#Basic For loop

print( "Print numbers from 0 to 3")
for i in range(4):
    print(i)

print() 

print("Print numbers from 1 to 100")

for i in range(1, 101):
    print(i)


print() 

#Using if else statement in for loop
print("Print Even and Odd numbers from 1 to 10")
for i in range(1, 11):

    if i % 2 == 0:
        print(i, "is Even")

    else:
        print(i, "is Odd")



print()  

#Nested For Loop
print("Uses of Nested loops")
for i in range(1, 6):

    for j in range(i):
        print("*", end=" ")

    print()