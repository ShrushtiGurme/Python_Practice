#Program to create a dictionary index and word pair 
a = "TOMMARROW IS WEEKEND AND NON-VEG SPECIAL"
l=a.split()
d={}
for i in l:
    d[i]=len(i)
print(d)

#to create a dictionary a char and itcorreonding uppercase character
s = 'sunday'
d={}
for i in s:
    d[i]=i.upper()
print(d)

#to create a dictionary asci and char pair
l=[89,51,111,77,108,120]
d={}
for i in l:
    d[i]=chr(i)
print(d)

#to create a dictionary words and it length pair
a = "TOMMARROW IS WEEKEND AND NON-VEG SPECIAL"
l=a.split()
d={}
for i in l:
    d[i]=len(i)
print(d)

#program to extract all the palindrome string present inside the given list
l=['malayalam','python','java','civic','level','radar']


