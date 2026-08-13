
#1. Check Positive Number

num = int(input("Enter a number: "))
if num > 0:
    print("Positive Number")


#2. Check Negative Number

num = int(input("Enter a number: "))
if num < 0:
    print("Negative Number")


#3. Check Zero

num = int(input("Enter a number: "))
if num == 0:
    print("Zero")


#4. Eligible to Vote

age = int(input("Enter your age: "))
if age >= 18:
    print("Eligible to Vote")


#5. Driving License

age = int(input("Enter your age: "))
if age >= 18:
    print("Eligible for Driving License")


#6. Pass Student

marks = int(input("Enter marks: "))
if marks >= 35:
    print("Pass")


#7. Salary Eligible   Sal > 10000

salary = int(input("Enter salary: "))
if salary > 10000:
    print("Salary Eligible")


#8. Adult Person--------age 18

age = int(input("Enter age: "))
if age >= 18:
    print("Adult Person")


#9. Temperature Check------35--hot

temperature = int(input("Enter temperature: "))
if temperature > 35:
    print("Hot")


#10. ATM Balance-----balance>0

balance = int(input("Enter account balance: "))
if balance > 0:
    print("Balance Available")

 
#11. Even Number

num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even Number")


#12. Odd Number

num = int(input("Enter a number: "))
if num % 2 != 0:
    print("Odd Number")


#13. Divisible by 5

num = int(input("Enter a number: "))
if num % 5 == 0:
    print("Divisible by 5")


#14. Divisible by 10

num = int(input("Enter a number: "))
if num % 10 == 0:
    print("Divisible by 10")


#15. Divisible by 3

num = int(input("Enter a number: "))
if num % 3 == 0:
    print("Divisible by 3")


#16. Multiple of 7

num = int(input("Enter a number: "))
if num % 7 == 0:
    print("Multiple of 7")


#17. Check Leap Year----%4

year = int(input("Enter year: "))
if year % 4 == 0:
    print("Leap Year")


#18. Square Greater Than 100----if**2>100

num = int(input("Enter a number: "))
if num ** 2 > 100:
    print("Square is Greater Than 100")


#19. Cube Greater Than 500---if **3

num = int(input("Enter a number: "))
if num ** 3 > 500:
    print("Cube is Greater Than 500")


#20. Number Ends with Zero

num = int(input("Enter a number: "))
if num % 10 == 0:
    print("Number Ends with Zero")
else:
    print("Number Does Not End with Zero")

# 31. Check List Empty--if len y==0

y = []
if len(y) == 0:
    print("List is Empty")
else:
    print("List is Not Empty")


# 32. List Length Greater Than 5

x = [10, 20, 30, 40, 50, 60]
if len(x) > 5:
    print("List Length is Greater Than 5")
else:
    print("List Length is Not Greater Than 5")


# 33. Number Exists in List--in

x = [10, 20, 30, 40, 50]
num = int(input("Enter a number: "))
if num in x:
    print("Number Exists in List")
else:
    print("Does Not Exist")


# 34. Largest Element Greater Than 100---max--if max(x)>100:

x = [10, 20, 30, 150]
if max(x) > 100:
    print("Largest Element is Greater Than 100")
else:
    print(" Not Greater Than 100")


# 35. Smallest Element Less Than 0
# x = [11, -5, 35, 507]

x = [11, -5, 35, 507]
if min(x) < 0:
    print("Smallest Element is Less Than 0")
else:
    print(" Not Less Than 0")


# 36. Sum Greater Than 500
x = [100, 200, 150, 90]
if sum(x) > 500:
    print("Sum is Greater Than 500")
else:
    print("Not Greater Than 500")


# 37. List Sorted (Ascending Order)---not guide
# x = [10, 20, 30, 40, 50]

x = [10, 20, 30, 40, 50]
if x == sorted(x):
    print("List is Sorted")
else:
    print("List is Not Sorted")


# 38. wap to check age>18 and salary is greater than 30000---and

age = 25
salary = 40000
if age > 18 and salary > 30000:
    print("Eligible")
else:
    print("Not Eligible")


# 39. wap to match Username and Password Match(user input)----user=admin,pass=123--if u==a and p==123

username = input("Enter Username: ")
password = input("Enter Password: ")
if username == "admin" and password == "123":
    print("Login Successful")
else:
    print("Login Failed")


# 40. wap to check Marks > 35 and Attendance > 75(take user input)

marks = int(input("Enter Marks: "))
attendance = int(input("Enter Attendance: "))
if marks > 35 and attendance > 75:
    print("Eligible")
else:
    print("Not Eligible")


# 41. wap to check the given number even and Positive

num = int(input("Enter a number: "))
if num % 2 == 0 and num > 0:
    print("Even and Positive")
else:
    print("Not Even and Positive")


# 42. wap to check given Number Between 1 and 100---if 1<=100

num = int(input("Enter a number: "))
if 1 <= num <= 100:
    print("Number is Between 1 and 100")
else:
    print("Number is Not Between 1 and 100")


# 43. wap to check the given number Divisible by 3 and 5

num = int(input("Enter a number: "))
if num % 3 == 0 and num % 5 == 0:
    print("Divisible by 3 and 5")
else:
    print("Not Divisible by 3 and 5")


# 44. wap to check the given number Divisible by 2 or 7

num = int(input("Enter a number: "))
if num % 2 == 0 or num % 7 == 0:
    print("Divisible by 2 or 7")
else:
    print("Not Divisible")


# 45. wap to check Name Starts with A and Ends with a
# name="Anita"

name = "Anita"
if name.startswith("A") and name.endswith("a"):
    print("Condition Satisfied")
else:
    print("Condition Not Satisfied")


# 46. wap to check Salary > 50000 or Experience > 5---user input or operator

salary = int(input("Enter Salary: "))
experience = int(input("Enter Experience: "))

if salary > 50000 or experience > 5:
    print("Eligible")
else:
    print("Not Eligible")

# 47. wap to check Temperature > 35 and Humidity > 80

temperature = int(input("Enter Temperature: "))
humidity = int(input("Enter Humidity: "))
if temperature > 35 and humidity > 80:
    print("Weather Condition Matched")
else:
    print("Weather Condition Not Matched")


# 48. wap to check if the student has scored 70% print "good luck "(take user input)--==
marks = int(input("Enter Percentage: "))
if marks == 70:
    print("Good Luck")
else:
    print("Percentage is not 70%")


# 49. wap to check which number is greater using if condition--user input
# a=98
# b=67

a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))
if a > b:
    print("First Number is Greater")
else:
    print("Second Number is Greater")

# 50. wap to check if the given string has even length of character
# s="hey guys you all are Osam"

s = input("Enter a string: ")
if len(s) % 2 == 0:
    print("String has Even Length")
else:
    print("String has Odd Length")



# 51. wap to check if the given number is divisible by 5 (take user input)

num = int(input("Enter a number: "))
if num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not Divisible by 5")

# 52. wap to check if the given programming is present in the list--in

p = ["java", "python", "c", "c++", "RUBy", "golang"]

program = input("Enter programming language: ")
if program in p:
    print("Programming is Present in List")
else:
    print("Not Present in List")

# 53. wap to check eligible to vote take user input as a age

age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")

# 54. wap to check if the given number is positive take user input

num = int(input("Enter a number: "))
if num > 0:
    print("Positive Number")
else:
    print("Not Positive Number")

# 55. wap to check if the given string is palindrome (take user input)

s = input("Enter a string: ")
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")

# 56. wap to check if the first letter in the given string is consonant---if x[0]not in a,e,i,o,u

s = "Lahari is a good student"

if s[0].lower() not in "aeiou":
    print("First Letter is Consonant")


# 57. wap to check the given string is uppercase or not (take user input)

s = input("Enter a string: ")
if s.isupper():
    print("Uppercase String")


# 58. wap to check the given value is string (take user input)

value = input("Enter a value: ")
if isinstance(value, str):
    print("It is a String")


# 59. wap to display "Python Coding" if the number is greater than 1 and less than 5 (take user input)

num = int(input("Enter a number: "))
if num > 1 and num < 5:
    print("Python Coding")
else:
    print("Number is Not in Range")


# 60. wap to check whether given number is negative and print "its negative guys"
num = int(input("Enter a number: "))
if num < 0:
    print("its negative guys")
else:
    print("its not negative guys")


# 61. wap to check whether given input is divisible by 2 and 6 if condition is True ,
# convert the given number to complex number.(take user input)
num = int(input("Enter a number: "))

if num % 2 == 0 and num % 6 == 0:
    num = complex(num)
    print(num)


# 62. wap to check whether the given number is even or not, if even store the value inside the list (take user input)
num = int(input("Enter a number: "))
lst = []
if num % 2 == 0:
    lst.append(num)
    print(lst)


# 63. wap to check whether a given value is divisible by 5 and 7,if the value is divisible then 
# display the square of the values (take user input)
num = int(input("Enter a number: "))
if num % 5 == 0 and num % 7 == 0:
    print(num ** 2)


# 64. wap to check whether a given value is present in between 45 and 200 and the number should
#  be divisible by 4 and 5 ,if satisfied, display the ascii characters (take user input)
num = int(input("Enter a number: "))
if 45 <= num <= 200 and num % 4 == 0 and num % 5 == 0:
    print(chr(num))


# 65. wap to checking if a string contains a substring
string = "hello world"
substring = "world"
if substring in string:
    print("Substring Present")
else:
    print("Substring Not Present")


# 66. wap to check whether a character is in the alphabet or not,if it is alphabet, 
# store the value inside a dict(key as a character and value as a ascii value)--empty dict, is alpha
ch = input("Enter a character: ")
d = {}
if ch.isalpha():
    d[ch] = ord(ch)
    print(d)


# 67. wap to check whether a character is in uppercase or not, if uppercase, convert to lowercase
#  and store the value inside the dictionary (character as key and ascii as value) take user input

ch = input("Enter a character: ")
d = {}
if ch.isupper():
    ch = ch.lower()
    d[ch] = ord(ch)
    print(d)


# 68. Write a program to check if a string ends with a period ('.').
s = input("Enter a string: ")
if s.endswith("."):
    print("String Ends with Period")


# 69. Write a program to check if 'a' is present in the string s = 'apple'.
s = "apple"
if "a" in s:
    print("a is Present")
else:
    print("Not Present")


# 70. Write a program to check if the first and last characters of a string are the same (e.g., x = 'level').
x = "level"
if x[0] == x[-1]:
    print("First and Last Characters are Same")
else:
    print("Characters are Not Same")



# 71. Write a program to check if a character is a vowel. (e.g., a = 'I')
a = input("Enter a character: ")
if a.lower() in "aeiou":
    print("Vowel")
else:
    print("Not a Vowel")


# 72. Write a program to check if a character is uppercase. (e.g., b = 'P')
b = input("Enter a character: ")
if b.isupper():
    print("Uppercase")
else:
    print("Not Uppercase")


# 73. Write a program to check if a character is lowercase. (e.g., c = 'k')
c = input("Enter a character: ")
if c.islower():
    print("Lowercase")
else:
    print("Not Lowercase")


# 74. Write a program to check if a character is a digit. (e.g., ch = '5')

ch = input("Enter a character: ")
if ch.isdigit():
    print("Digit")
else:
    print("Not a Digit")


# 75. Write a program to check if the ASCII value of a character is greater than 100. (e.g., z = 'd')if ord(z)>100

z = input("Enter a character: ")
if ord(z) > 100:
    print("ASCII value is Greater than 100")
else:
    print("ASCII value is Not Greater than 100")


# 76. Write a program to check if 5 exists in a list. (e.g., lst = [2, 4, 5])

lst = [2, 4, 5]
if 5 in lst:
    print("5 Exists in List")
else:
    print("5 Does Not Exist in List")


# 77. Write a program to check if the last element in a list is even. (e.g., l = [1, 2, 4])if %2==0

l = [1, 2, 4]
if l[-1] % 2 == 0:
    print("Last Element is Even")
else:
    print("Last Element is Odd")


# 78.Allow withdrawal only if the balance is sufficient.
balance = 10000
withdraw = 3000
if withdraw <= balance:
    print("Withdrawal Allowed")
else:
    print("Insufficient Balance")


# 79.Login only if the username and password are correct.
# username = "admin"
# password = "1234"

username = input("Enter Username: ")
password = input("Enter Password: ")
if username == "admin" and password == "1234":
    print("Login Successful")
else:
    print("Invalid Username or Password")


# 80.Verify the entered OTP.
# otp = 4567
# entered = 4567

otp = 4567
entered = int(input("Enter OTP: "))
if otp == entered:
    print("OTP Verified")
else:
    print("Invalid OTP")


# 81.Book a ticket only if seats are available.---if seat>0
# seats=15

seats = 15
if seats > 0:
    print("Ticket Booked")
else:
    print("No Seats Available")


# 82.Allow an A-rated movie only for adults.
# age=20

age = int(input("Enter age: "))
if age >= 18:
    print("Allowed to Watch A-rated Movie")
else:
    print("Not Allowed")


# 83.show a message if there is money in the account.
# balance = 5000

balance = 5000
if balance > 0:
    print("Money Available in Account")
else:
    print("No Money Available")


# 84.Eligible only if salary is above ₹30,000.
# salary = 45000

salary = 45000
if salary > 30000:
    print("Eligible")
else:
    print("Not Eligible")


# 85.Students with 75% or more attendance can write the exam.
# attendance = 82

attendance = 82
if attendance >= 75:
    print("Can Write Exam")
else:
    print("Cannot Write Exam")


# 86.Employees with more than 5 years of experience receive a bonus
# experience=6

experience = 6
if experience > 5:
    print("Bonus Received")
else:
    print("No Bonus")


# 87.Customers receive a discount if they spend ₹5,000 or more.
# bill=6500

bill = 6500
if bill >= 5000:
    print("Discount Available")
else:
    print("No Discount")


# 88. Write a program to check if a credit card number is 16 digits and contains only digits. (e.g., cc = '1234567812345678')

cc = input("Enter Credit Card Number: ")
if len(cc) == 16 and cc.isdigit():
    print("Valid Credit Card Number")
else:
    print("Invalid Credit Card Number")


# 89.Write a program to check if a number is divisible by both 3 and 7. (e.g., num = 42)

num = int(input("Enter a number: "))
if num % 3 == 0 and num % 7 == 0:
    print("Divisible by Both 3 and 7")
else:
    print("Not Divisible by Both 3 and 7")


# 90.Write a program to check if the given string is a palindrome. (Take user input)

s = input("Enter a string: ")
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")