#Modules=>func will not execute
#one folder=>2 files i/p gn in one files and with the func name o/p is got
#calculate folder name
#calc.py,demo.py are the files inside
#calc.py
def add():
    return "addition"
def sun():
    return "subtraction"
#demo.py
#import calc
from calc import *#to import all the funcs
result=calc.add()
print(result) 