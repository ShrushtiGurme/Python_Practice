''''def pali(a):
	if a==a[::-1]:
		print("palindrome")
	else:
		print("not palindrome")
pali('nitin')


def pali_num(num):
	res=0
	dum=num
	while num>0:
		id=num%10
		res=(res*10)+id
		num=num//10
	if res==dum:
		print('palindrome')
pali_num(int(input('enter number: ')))


def check_spl(st):
	out=''
	for i in st:
		if not ('A'<=i<='Z' or 'a'<=i<='z' or '0'<=i<='9'):
			out=out+i
	print(out)
check_spl(input("enter the string:"))


#find addition of digit program
def add_digit(st):
	out=0
	for i in st:
		if i.isdigit():
			out+=int(i)
	print(out)
add_digit(input('enter the string:'))

#a=258764319 seperate the even odd number from given String



def reverse_word_order(sentence):
    words = sentence.split()
    reversed_words = words[::-1]
    print(" ".join(reversed_words))
a = 'hii hello how are you'
reverse_word_order(a)

#positional argument 
def Scr(x):
    z=x.split()
    c=z[::-1]
    m=' '.join(c)
    print(m)
Scr('hii helloo how are you')

for i in range(1,6)
if i==2
	continue
  

#--------------------------------------------------------------------------------------------------------------------------
---------------------------------------------------------------------------------------------------------

def xyz(a,b):
    yield a+b
    yield a-b
    yield a*b
print(list(xyz(10,5)))


def xyz(a,b):
    yield a+b
    yield a-b
    yield a*b
k=xyz(30,10)
print(next(k))
print(next(k))
print(next(k))


#fetch value which only divisible only by 5
def xyz():
    a=[10,20,30,40,50,60,45,12,44]
    out=[]
    for i in a:
        if i%5==0:
            out.append(i)
    yield out
print(list(xyz()))
    
a=['donkey','dog','cat','billi','mulgi','gadhav']#output should be even length charcters 


#fetch single valued datatype
def xyz():
    a = [10, 4j + 9, "mina", 23, "hello", 1111, 1234, [10, 40, 90], 92.5]
    out=[]
    for i in a:
        if type(i)==int and str(i)==str(i) [::-1]:
            out+=[(i,len(str(i)))]
    yield out
print(list(xyz()))
'''

#WAP to generate a+b,a-b,a*b,a/b by taking a and b from user
def xyz(a,b):
    yield a+b
    yield a-b
    yield a*b
    yield a/b
k=xyz(30,10)
print(next(k))
print(next(k))
print(next(k))
print(next(k))

#wap to return a iterator which is havving uare root of valueprent in the list
l=[32,36,49,81,9,16]





