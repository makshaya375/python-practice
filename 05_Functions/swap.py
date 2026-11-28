a=2
b=1
#swap with initializing
c=a#c=2
a=b#a=1
b=c#b=2
print("a:",a)
print("b:",b)
#swap with maths
a=4
b=5
a=a+b#increase the bit size
b=a-b#instead b=a^b(use xor)
a=a-b
print("a:",a)
print("b:",b)
#single line swap
a=7
b=8
a,b=b,a#tuple packing and unpacking
print("a:",a)#a,b=>unpacking..b,a=>packing
print("b:",b)
