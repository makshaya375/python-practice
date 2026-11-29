#func without name
# def func(num):
#     return num*num
func=lambda num:num*num
result=func(5)
print(result)
add=lambda a,b:a+b
result2=add(2,2)
print(result2)
#trivia
#using lambda func take i/p if even print even orelse odd
check_even_odd = lambda x: "Even" if x % 2 == 0 else "Odd"
print(check_even_odd(9))  # Output: Even
