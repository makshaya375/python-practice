#try,exception,finally
try:
    num=int(input("enter a number:"))
    print(1/num)
except ZeroDivisionError:
    print("cant divide by zero")
except ValueError:
    print("must be a number")
except Exception:
    print("something wrong")
finally:
    print("do some cleanup")