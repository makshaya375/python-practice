#o.o/p[1,2,3,4]=>n.o/p[2,4,6,8]
#map=>takes 2 values => map(function,values)
#to create a function with our need
from functools import  reduce
nums2=[10,55,32,75,90,41,68]
def double_it(n):
    return n*2
def sum_it(a,b):
    return a+b
result=list(filter(lambda n:n>50,nums2))
doubles=list(map(double_it,result)) #lambda func=>doubles=list(map(lambda n:n*2,result))
sum=reduce(sum_it,doubles)#sum=reduce(lambda a,b:a+b,doubles)
print(result)
print(doubles)
print(sum)
