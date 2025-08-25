#........ Part -1 Python Basics (Variables)"



#"1. Print Your Name with your Father name and Date of birth using suitable escape sequence character"
print("Name: SHAYAN")
print("Father Name: ADNAN")
print("Date of Birth: 01-01-2005")

#"2. Write your small bio using variables and print it using print function"
name = "SHAYAN"
age = 20
city = "Karachi"
profession = "Student"
print("Name:", name)
print("Age:", age)
print("City:", city)
print("Profession:", profession)

#"3. Write a program in which use all the operators we can use in Python
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)


print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

#"4.- Mention Marks of English , Islamiat and Maths out of 100 in 3 different variables\n", "
#  - Mention Variable of Total Marks and assign 300 to it\n", " - Calculate Percentage" ]
english = 85
islamiat = 75
maths = 90
total_marks = 300
percentage = (english + islamiat + maths) / total_marks * 100
print("Percentage:", percentage)

 
 
 #........ Part -2 Python Basics (Conditional Statements)"


#"1) A company decided to give bonus of 5% to employee if his/her year of service is more than 5 years.
# \n", "Ask user for their salary and year of service and print the net bonus amount."

salary = float(input("Enter your salary: "))
years = int(input("Enter your years of service: "))
if years > 5:
    bonus = salary * 0.05
else:
    bonus = 0
print("Bonus:", bonus)

 #"2) Write a program to check whether a person is eligible for voting or not. if age > 17 eligible otherwise not eligible"

age = int(input())
if age > 17:
    print("Eligible")
else:
    print("Not Eligible")

# "3) Write a program to check whether a number entered by user is even or odd.

num = int(input())
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 4) Write a program to check whether a number is divisible by 7 or not.
num = int(input())
if num % 7 == 0:
    print("Divisible by 7")
else:
    print("Not Divisible by 7")

# 5) Write a program to display "Hello" if a number entered by user is
#  a multiple of five, otherwise print "Bye".
num = int(input())
if num % 5 == 0:
    print("Hello")
else:
    print("Bye")

# 6) Write a program to calculate the electricity bill based on given criteria.
units = int(input())
if units <= 100:
    bill = 0
elif units <= 300:
    bill = (units - 100) * 5
else:
    bill = (200 * 5) + (units - 300) * 10
print(bill)

# 7) Write a program to display the last digit of a number.
num = int(input())
print(num % 10)


# 9) Take values of length and breadth of a rectangle from user and print if it is square or rectangle.
length = int(input())
breadth = int(input())
if length == breadth:
    print("Square")
else:
    print("Rectangle")

# 10) Take two int values from user and print greatest among them.
a = int(input())
b = int(input())
if a > b:
    print(a)
else:
    print(b)

# 11) A shop will give discount of 10% if the cost of purchased quantity is more than 1000.
qty = int(input())
cost = qty * 100
if cost > 1000:
    cost = cost - (cost * 0.1)
print(cost)

# 12) A school has grading system based on marks.
marks = int(input())
if marks < 25:
    print("F")
elif marks < 45:
    print("E")
elif marks < 50:
    print("D")
elif marks < 60:
    print("C")
elif marks < 80:
    print("B")
else:
    print("A")

# 13) Take input of age of 3 people by user and determine oldest and youngest among them.
age1 = int(input())
age2 = int(input())
age3 = int(input())
print("Oldest:", max(age1, age2, age3))
print("Youngest:", min(age1, age2, age3))

# 14) Calculate attendance percentage and check if student can sit in exam.
classes_held = int(input())
classes_attended = int(input())
attendance = (classes_attended / classes_held) * 100
print(attendance)
if attendance >= 75:
    print("Allowed")
else:
    print("Not Allowed")

# 15) Modify above question to allow student to sit if he/she has medical cause.
classes_held = int(input())
classes_attended = int(input())
attendance = (classes_attended / classes_held) * 100
medical = input()
print(attendance)
if attendance >= 75 or medical.upper() == 'Y':
    print("Allowed")
else:
    print("Not Allowed")

# 16) Write a program to check if a year is leap year or not.
year = int(input())
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not Leap Year")

# 17) Ask user to enter age, gender (M or F), marital status (Y or N) and print place of service.
age = int(input())
gender = input()
marital_status = input()
if gender.upper() == 'F':
    print("Urban Areas Only")
elif gender.upper() == 'M' and 20 <= age <= 40:
    print("Anywhere")
elif gender.upper() == 'M' and 40 < age <= 60:
    print("Urban Areas Only")
else:
    print("ERROR")
