from array import *
arr1=array('i',[1,2,3,4,5])#keyword for integer/array module
print (type(arr1))
print(arr1)
print(arr1.tolist())
print(arr1.buffer_info())#gives the id and lenght
#to print values in one by one
for values in arr1:
    print(values)
#trivia
arr=array('f',[2.5,4.8,-3.2,6.7])
for i in arr:
    if i<0:
        continue
    print(i)
