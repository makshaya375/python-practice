def add():
    a=2
    b=3
    c=a+b
    print(c)
add()   #to call the func

def add(x,y):
    a=x
    b=y
    c=a+b
    return c
result = add(3,4)
print("result is",result)
result = add(43,4)#code reuseability
print("result is",result)

