def square(num):
    return num*num
def cube(num):
    return num*num*num
def operate(num,operation):
#     return operation(num)  #square(num)
# value=4
# result=operate(value,square)
# print(result)
      for i in num:
           result=operation(i)
           print(result)
num=[1,2,3]
operate(num,cube)