#list=> [] mutable ie., values can change or alter or delete
num=[1,2,3]
text=['dog','cat']
mix=[num,text]
print(mix)
print(num)
num.append(22)
print(num)
num.count(2)
print(num)
num.insert(1,'goat')
print(num)
num.remove(22)#values in the list
print(num)
num.pop(0)# can give in index value
print(num)
num.pop()#remove the last element(stack=>last in 1st out)
print(num)
num.append([4,5,6])#adds as a single element
print(num)
num.extend([4,5,6])#adds separately
print(num)
del num[0:2]#range uses=> []
print(num)
num2=[84,27,8,47,22]
num2.sort()#1st function then print cant do the same at a time
print(num2)
num2.reverse()
print(num2)
num2[0:1]=[1,2]#change the values
print(num2)