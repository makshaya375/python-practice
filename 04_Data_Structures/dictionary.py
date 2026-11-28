#dictionary=>{keys:values}
dic={1:'apple',2:'ball',3:'cat',4:'dog'}
print(dic[2])
print(dic.get(1))#get=>keyword to get the result & gives o/p none incase for an error
print(dic.get(5,'not found')) #(1st value for if case,2nd for else)
#keys are the set which not support a duplicate 
#values are the list support the duplicate
keys={'abc','def','ghi','jkl'}
values=[123,456,789,101112]
#for combining keys and values zip() is used
dict1=dict(zip(keys,values))
print(dict1)
dict1.pop('ghi')
print(dict1)
del dict1['abc']
print(dict1)
obj={'num':[1,2,3],'alpha':'abcd','operations':{'arithematic':('+','-','*','/','%')},'logical':{'and','or','not'}}
print(obj['alpha'])
print(obj['operations'])
