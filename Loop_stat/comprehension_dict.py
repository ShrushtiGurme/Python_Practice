'''#print({i: i**2 for i in range(1,16)})
d={'name':'king','age':36,'address':'china'}
print({v:len(v) for v in d.values()})
i=[2,3,4,1,6,2,7,8,4]


# Q1] wap to create a dictionary key by taking from list,values are square of that key
l=[2,3,4,1,6,2,7,8,4]
d={}
for i in l:
    d[i]=i**2


# Q2] wap to create a dictionary of valueand index pair
i={"google","apple","python","java"}
d={v: k for k, v in enumerate(i)}
print(d)   

#Q 3] wap create a dictionary having first character of word pair if word having even length
l=["google","apple","python","java"]
d={v[0]:len(v) for v in l if len(v)%2==0}
print(d)


#Q 4] wap to check length of words and create a dictionary having word and its word pair if it is 
# even odd as it is else reverse 
l=["google","apple","python","java"]
d={v: len(v) if len(v) % 2 == 0 else v[::-1] for v in l}
print(d)

#Q 5]WAP TO CHECK ELEMENTS IS PALINDROME  KEY AND VALUE SHOULD BE SAME ELSE VALUE IS REVERSE OF KEY
l=['malayalam','python','java','civic','level','radar']
d={v: v if v == v[::-1] else v[::-1] for v in l}
print(d)
'''

#Q 1]wap to find square and cube of given number


