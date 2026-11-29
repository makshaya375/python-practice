a=10#global variable
def something():
    print("inside:",a)#both the inside and outside o/p will be displayed
something()
print("outside:",a)
b=12
def something2():
    print(globals()['b'])#print global in local #to modify #print(globals()['b'])=22
    b=22#local variable  
    print("inside:",b)
something2()
print("outside:",b)
