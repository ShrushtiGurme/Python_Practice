#LAMBDA 
#1] MAP

#squere of given number
a=[1,2,3,4,5]
b=list(map(lambda x:x**2,a))
print(b)

#WAP to create a list of first characters from each name
name=["manu","rohit","sita","ram","shyam"]
first_chars=list(map(lambda x:x[0],name))
print(first_chars)

#wap to return list of name and length pair.
name=['laptop','mouse','keyboard','monitor']
name_length=list(map(lambda x:(x,len(x)),name))
print(name_length)

#wap to print m of indices from both list
l1=[2,3,4,5,6]
l2=[3,4,5,8,9]
m=list(map(lambda x,y:x+y,l1,l2))
print(m)

#wap to make a pair of name and age 
name=["a","b","c","d"]
age=[20,35,21,56]
pair=list(map(lambda x,y:(x,y),name,age))
print(pair)

#wap to return if the key individual return its value else return its type
d={10:"ten","hai":"value",(1,2,3):"colln",(1,2):"decimal"}
result=list(map(lambda x: d.get(x, type(x)), d))
print(result)

#wap to retun list having only even values
l=[4,3,5,6,7,8,10]
even=list(filter(lambda x:x%2==0,l))
print(even)

#wap to return list having only flowers in the list.
flower=["sun flower","banana tree","marigold flower","lily flower","lotus flower"]
flower_list=list(filter(lambda x: "flower" in x, flower))
print(flower_list)

#wap to return a list having element which are starting with consonants
words=["hello","guys","please","respond","to","insta","computer"]
consonant_words=list(filter(lambda x: x[0] not in "aeiou", words))
print(consonant_words)

#wap to build a list with only even length strings using filter.
strings=["apple","banana","cherry","date","berry"]
even_length_strings=list(filter(lambda x: len(x)%2==0, strings))
print(even_length_strings)

#wap to return only positive values in the list using filter
numbers=[-5,3,-2,7,-1,4]
positive_numbers=list(filter(lambda x: x > 0, numbers))
print(positive_numbers)