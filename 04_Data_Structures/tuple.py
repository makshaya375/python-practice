#tuple=>() ie., the values cannot be change
tup=[1,3,2]#list bcoz of the brackets
print(type(tup))
tup=(3,5,6,7,8)#() for tuple
print(type(tup))
print(tup[2])#index values are always mentioned by []
tupA=(12,'doremon',25.6)
num,name,num1=tupA  #assigning variables to func name
print(name)
tupB=(16,'nobita',[12,34,56,78])
tupB[2][1]=24 #cannot change the values inside the tuple ..but list is mutable so list inside the tuple can be change
print(tupB)
tupB=(16,'nobita',[12,34,56,78])
# tupB[0]=11 #'tuple' object does not support item assignment
# print (tupB)
print('nobita' in tupB)#boolean result for the condition
