a=3
b=3
print(id(a))#both id are same if the value is same (garbage collection)
print(id(b))#avoiding taking all the same values again and again
a='rosy'
b='rosy'
print(id(a))#also includes small string
print(id(b))
#but not suitable for multiple str or a sentence or for a larger number
sen='this is the book he is looking for'
sen2='this is the book he is looking for'
print(id(sen))
print(id(sen2))
c=100000
d=100000
print(id(c))
print(id(d))