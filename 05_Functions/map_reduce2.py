#trivia
#reduce and map func =>sum of cubes
from functools import reduce
num=[2,3,4]
cubes=list(map(lambda a:a*a*a,num))
sum_of_cubes=reduce(lambda a,b:a+b,cubes)
print(cubes)
print(sum_of_cubes)