#poly=>many morphism=>forms
#one thing many forms
#duck typing=>class the func looks similar(eg..if crow quacks =>duck)
class summation:
    def sum(self,*args):
        ans=0
        for i in args:
            ans+=i
        return ans 
summation=summation()
print(summation.sum(1,4,6,8,4,8))