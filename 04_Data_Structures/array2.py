from array import *
arr1= array('i',[1,2,3,4,5])
arr2=arr1
arr1[2]=22
print(arr1)
print(arr2)#both the values are changed to avoid this
arr1= array('i',[1,2,3,4,5,6])#aovding takes the space in excel
arr2=array('i',arr1.tolist())#arr2=array(arr1.typecode,(n for n in arr1))
arr1[2]=33
print(arr1)
print(arr2)