# IF-ELIF-ELSE STATEMENT

marks = int(input("Enter Your Marks: "))

# Check student's grade
if marks >= 80 and marks <= 100:
    print("Grade: A+")

elif marks >= 70 and marks < 80:
    print("Grade: A")

elif marks >= 60 and marks < 70:
    print("Grade: A-")

elif marks >= 50 and marks < 60:
    print("Grade: B")

elif marks >= 40 and marks < 50:
    print("Grade: C")

elif marks >= 33 and marks < 40:
    print("Grade: D")

elif marks >= 0 and marks < 33:
    print("Grade: F")
else:
    print("Invalid Marks")

print("Result Published!")