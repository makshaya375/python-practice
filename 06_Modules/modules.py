#modules=> grouping related functions
import math
a=25
print(math.sqrt(a))#sqrt is the funct under the module math
#another way 
from math import sqrt,ceil,floor,pow,fabs #import math as m
print(sqrt(a))
print(ceil(59.4))# gives the top value..greatest value
print(floor(59.4))# gives the lowest value..smallest value
print(pow(2,2))
print(fabs(-10))#fabs=> allow only +ve int