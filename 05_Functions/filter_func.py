#from one to another 
nums=[2,5,3,7,8,4,1]
# evens=[]
# for i in nums:
#     if i%2==0:
#         evens.append(i)
#filter(function,iterable) takes 2 values
def is_even(n):#by lambda fun=>is_even=lambda n:n%2==0
    return n%2==0#true => go to nxt step
evens=list(filter(is_even,nums))#inbuilt function
print(evens)
#trivia to filter num>50
nums2=[10,55,32,75,90,41,68]
result=list(filter(lambda n:n>50,nums2))
print(result)
