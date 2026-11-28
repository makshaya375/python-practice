def add(num1,num2=0):#default arguments
    return num1+num2#takes this func for 2 values orelse the next function
def add(num1,num2,num3,num4):#default arguments
    return num1+num2
result=add(3,5,6,7)
print(result)
#if we pass more values=>error//to avoid this
#if we give 100 plus values to avoid writting all the values
#variable length aruguments
def add(num1,*num2):# using the * the values after the 1st will become a tuple of the next value
    sum=num1
    for n in num2:
        sum += n
    return sum
result=add(1,2,3,4,5)
print(result)