#func calling itself
import sys
from time import sleep
sys.setrecursionlimit(10)
print(sys.getrecursionlimit())
count=1
def a():
    global count
    print("hello",count)
    count=count+1
    sleep(0.002)
    a()
a()
#trivia
#print 1-10 using recursion and if cdtn
# def b(n):
#     if n>10:
#         return
#     print(n)
#     b(n+1)
# b(1)