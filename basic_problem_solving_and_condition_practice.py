#12.
name= input("Enter Your Name :")
print("Welcome,", name)

#13.
a=input("Enter First Value:")
b=input("Enter Second Value:")

print("Sum of two values is:", int(a)+int(b))

#14.
c=float(input("Enter the weight of sugar:"))
print(c*2)

#17.
x=float(input("Enter the value of length:"))
y=float(input("Enter the value of width:"))

print("Area of rectangle is : ", x*y)
print("Perimeter of rectangle is : ", 2*(x+y))

#18.
p=int(input("Enter the total number of Puri :"))
P=int(input("Enter the total number of Person :"))

print("After Distribution There are ", p%P, "puris left.")

#19.
i=int(input("Enter an Integer Number:"))
print("The last digit of the given number is :",i%10)

#20.
puri=int(input("Enter the price of Puri:"))
singara=int(input("Enter the price of Singara:"))
tea=int(input("Enter the price of Tea:"))

print("Total Bill is : ",puri+singara+tea)

#22.
m1=int(input("Enter Product Price:"))
m2=int(input("Enter Amount Paid:"))
print("Change to Return : ",m2-m1)

#23.
num=int(input("Enter a number:"))
if num%2==0:
    print("The given number is Even")

else:
    print("The given number is Odd")


#24.
marks=int(input("Enter Your Marks:"))

if marks>=33:
    print("Pass")

else:
    print("Fail")


#25.
num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))

if num1 > num2:
    print("Maximum Number:", num1)
elif num2 > num1:
    print("Maximum Number:", num2)
else:
    print("Both numbers are equal")

#26.
bill = int(input("Enter Your Bill: "))

if bill >= 50:
    bill = bill - 5

print("Final Bill:", bill)

#27.
stock = int(input("Enter Available Stock: "))
demand = int(input("Enter Customer Demand: "))

if stock >= demand:
    print("Available")
else:
    print("Stock not enough")


#29.
Bill = int(input("Enter Canteen Bill: "))
paid = int(input("Enter Amount Paid: "))

if paid >= Bill:
    print("Change to Return:", paid - Bill)
else:
    print("Amount Short:", Bill - paid)


#30.
s = int(input("Enter Singara Quantity: "))
t = int(input("Enter Tea Quantity: "))

b = (s * 10) + (t * 15)

if b >= 50:
    b = b - 5

print("Final Bill:", b)