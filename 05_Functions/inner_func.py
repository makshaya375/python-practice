def outer():
    print("in outer func")
    def inner(num):
        print("in inner func",num)
    #inner()
    return inner
something=outer()#calls the inner function
something(5)