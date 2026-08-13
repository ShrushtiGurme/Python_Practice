'''
#1. Check Positive Number
num=int(input("Enter a number: "))
def check_positive(num):
    if num > 0:
        return True
    else:
        return False
result = check_positive(num)
print( result)

#2. Check Negative Number
num=int(input("Enter a number: "))
def check_negative(num):
    if num < 0:
        return True
    else:
        return False
result = check_negative(num)
print( result)

#3. check zero
num=int(input("Enter a number: "))
def check_zero(num):
    if num == 0:
        return True
    else:
        return False
result = check_zero(num)
print(result)

#4. Eligible to Vote
age=int(input("Enter your age: "))
def check_voting_eligibility(age):
    if age >= 18:
        return True
    else:
        return False
result = check_voting_eligibility(age)
print(result)


#5. Driving License
age=int(input("Enter your age: "))
def check_driving_eligibility(age):
    if age >= 18:
        return True
    else:
        return False
result = check_driving_eligibility(age)
print(result)

#6. Pass Student
marks=int(input("Enter your marks: "))
def check_pass_student(marks):
    if marks >= 40:
        return True
    else:
        return False
result = check_pass_student(marks)
print( result)

#7. Salary Eligible   Sal > 10000
salary=int(input("Enter your salary: "))
def check_salary_eligibility(salary):
    if salary > 10000:
        return True
    else:
        return False
result = check_salary_eligibility(salary)
print(result)

#8. Adult Person--------age 18
age=int(input("Enter your age: "))
def check_adult(age):
    if age >= 18:
        return True
    else:
        return False
result = check_adult(age)
print(result)

#9. Temperature Check------35--hot
temperature=float(input("Enter the temperature: "))
def check_hot_temperature(temperature):
    if temperature > 35:
        return True
    else:
        return False
result = check_hot_temperature(temperature)
print(result)

#10. ATM Balance-----balance>0
balance=float(input("Enter your ATM balance: "))
def check_atm_balance(balance):
    if balance > 0:
        return True
    else:
        return False
result = check_atm_balance(balance)
print(result)

#11 even number
num=int(input("Enter a number: "))
def check_even(num):
    if num % 2 == 0:
        return True
    else:
        return False
result = check_even(num)
print(result)

#12 odd number
num=int(input("Enter a number: "))
def check_odd(num):
    if num % 2 != 0:
        return True
    else:
        return False
result = check_odd(num)
print(result)

#13. Divisible by 5
num=int(input("Enter a number: "))
def check_divisible_by_5(num):
    if num % 5 == 0:
        return True
    else:
        return False
result = check_divisible_by_5(num)
print(result)

#14 Divisible by 3
num=int(input("Enter a number: "))
def check_divisible_by_3(num):
    if num % 3 == 0:
        return True
    else:
        return False
result = check_divisible_by_3(num)
print(result)

#15. Divisible by 10
num=int(input("Enter a number: "))
def check_divisible_by_10(num):
    if num % 10 == 0:
        return True
    else:
        return False
result = check_divisible_by_10(num)
print(result)

#16. Multiple of 7
num=int(input("Enter a number: "))
def check_multiple_of_7(num):
    if num % 7 == 0:
        return True
    else:
        return False
result = check_multiple_of_7(num)
print(result)


#17. Check Leap Year----%4
year=int(input("Enter a year: "))
def check_leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print("True")
    else:
        print("False")
check(year)

#18. Square Greater Than 100----if**2>100
num=int(input("Enter a number: "))
def check_square_greater_than_100(num):
    if num ** 2 > 100:
        print("True")
    else:
        print("False")
check(num)

#19. Cube Greater Than 500---if **3
num=int(input("Enter a number: "))
def check_cube_greater_than_500(num):
    if num ** 3 > 500:
        print("True")
    else:
        print("False")
check_cube_greater_than_500(num)

#20. number endwith 0
num=int(input("Enter a number: "))
def check_ends_with_0(num):
    if num % 10 == 0:
        print("True")
    else:
        print("False")
check_ends_with_0(num)

#21. Empty String--if''==str
string=input("Enter a string: ")
def check_empty_string(string):
    if string == "":
        print("True")
    else:
        print("False")
check_empty_string(string)

#22. Name Starts with A
name=input("Enter a name: ")
def check_name_starts_with_a(name):
    if name[0] == "A":
        print("True")
    else:
        print("False")
check_name_starts_with_a(name)

#23. Name Ends with n
name=input("Enter a name: ")
def check_name_ends_with_n(name):
    if name[-1] == "n":
        print("True")
    else:
        print("False")
check_name_ends_with_n(name)

#24. Length Greater than 5--len>5
string=input("Enter a string: ")
def check_length_greater_than_5(string):
    if len(string) > 5:
        print("True")
    else:
        print("False")
check_length_greater_than_5(string)

#25. Check Uppercase 
string=input("Enter a string: ")
def check_uppercase(string):
    if string.isupper():
        print("True")
    else:
        print("False")
check_uppercase(string)


#26. Check Lowercase
string=input("Enter a string: ")
def check_lowercase(string):
    if string.islower():
        print("True")
    else:
        print("False")
check_lowercase(string)

#27. Check Alphabet only
string=input("Enter a string: ")
def check_alphabet(string):
    if string.isalpha():
        print("True")
    else:
        print("False")
check_alphabet(string)

#28. Check Alphanumeric
string=input("Enter a string: ")
def check_alphanumeric(string):
    if string.isalnum():
        print("True")
    else:
        print("False")
check_alphanumeric(string)

#29. Check Digit
string=input("Enter a string: ")
def check_digit(string):
    if string.isdigit():
        print("True")
    else:
        print("False")
check_digit(string)

#30. Check Space
string=input("Enter a string: ")
def check_space(string):
    if string.isspace():
        print("True")
    else:
        print("False")
check_space(string)

#31. Check List Empty--if len y==0
a = eval(input("Enter a list: "))
def check(a):
    if len(a) == 0:
        print("True")
    else:
        print("False")
check(a)

#32. List Length Greater Than 5
a = eval(input("Enter a list: "))
def check(a):
    if len(a) > 5:
        print("True")
    else:
        print("False")
check(a)

#33.Number Exists in List--in
num=int(input("Enter a number: "))
a = eval(input("Enter a list: "))
def check_list(num, a):
    if num in a:
        print("True")
    else:
        print("False")
check_list(num, a)

#34.Largest Element Greater Than 100---max--if max(x)>100:
a = eval(input("Enter a list: "))
def check_largest_element_greater_than_100(a):
    if max(a) > 100:
        print("True")
    else:
        print("False")
check_largest_element_greater_than_100(a)

#35. Smallest Element Less Than 0 Program
x = [11, -5, 35, 507]
x=eval(input("Enter a list: "))
def check_smallest_element_less_than_0(x):
    if min(x) < 0:
        print("True")
    else:
        print("False")
check_smallest_element_less_than_0(x)

#36.Sum Greater Than 500
x = [100, 200, 150, 90]
def check_sum_greater_than_500(x):
    if sum(x) > 500:
        print("True")
    else:
        print("False")
check_sum_greater_than_500(x)

#37.List Sorted (Ascending Order)---not guide
x = [10, 20, 30, 40, 50]
a = eval(input("Enter a list: "))
def check_list_sorted(a):
    if a == sorted(a):
        print("True")
    else:
        print("False")
check_list_sorted(a)

#38.wap to check age>18 and salary is greater than 30000---and , age = 25,salary = 40000.
age = int(input("Enter your age: "))
salary = int(input("Enter your salary: "))
if age > 18 and salary > 30000:
    print("Eligible")
else:
    print("Not Eligible")

    
#39.wap to match Username and Password Match(user input)----user=admin,pass=123--if u==a and p==123

admin_username = "admin"
admin_password = "123"
if admin_username == "admin" and admin_password == "123":
    print("both Match")
else:
    print("both does not match")

    
#40.wap to check Marks > 35 and Attendance > 75(take user input)
attendance = int(input("Enter your attendance percentage: "))
marks = int(input("Enter your marks: "))
if marks > 35 and attendance > 75:
    print("Eligible")
else:
    print("Not Eligible")
'''
41.wap to check the given number even and Positive

'''
42.wap to check given Number Between 1 and 100---if 1<=100

43.wap to check the given number Divisible by 3 and 5

44.wap to check the given number Divisible by 2 or 7

45.wap to check Name Starts with A and Ends with a
name="Anita"

46.wap to check Salary > 50000 or Experience > 5---user input or operator

47.wap to check Temperature > 35 and Humidity > 80


48.wap to check if the student has scored 70% print "good luck "(take user input)--==


49.wap to check which number is greater using if condition--user input
a=98
b=67



# 50.wap to check if the given string has even length of character
s="hey guys you all are Osam"
if len(s)%2==0:
    print("True")
else:   
    print("False")
'''