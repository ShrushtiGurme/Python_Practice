
#from 1 to 100 
i=1
while i<=100:#this is a stopping condition
    print(i)
    i+=1

#100 to 1 reverse number
i=99
while i>=1:
    print(i)
    i-=1

#to check whether the number palindrome or not
num=input("Enter the number:")
if num==num[::-1]:
    print(" is a palindrome")
else:
    print("is a palindrome")


#program to check the length of the string without using len() function
a = input("Enter the string: ")
count = 0
for char in a:
    count +=1
print("length of the string is: ",count)



#program to print square from 1 to 10
num = 1
while num <=10:
    print(f"Square of {num} is {num ** 2} ")
    num+=1

#program to print cube from 1 to 10
num = 1
while num <=10:
    print(f"cube of {num} is {num ** 3} ")
    num+=1

#program to print the following output
ascii_val = 97
while ascii_val <= 122:
    print(f"character: {chr(ascii_val)} | ASCII Value:{ascii_val}")
    ascii_val += 1


#WAP to reverse a string without slicing
i = "python programming"
reversed = ""
index = len(i) - 1
while index >= 0:
    reversed += i[index]
    index -= 1
print("original",i)
print("REVERSED:",reversed)

#program to check the length of the string without using len() function
a = "Python program"
temp = a
count = 0
while temp != "":
    count += 1
    temp = temp[1:]
print("original:",a)
print("lenght of String is:", count)