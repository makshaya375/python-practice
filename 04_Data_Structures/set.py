#set=> unorderd collections of unique values {}
set4={12,45,67,34,22,12}#hashing=>store the number based on the hash value 
print(set4)#speed up the process of speeding and fetching
print(12 in set4)
set1=set('abcdefgh')#set1={'a','b','c','d','e','f','g','h'}
set2=set('aeiouxyz')
print(set1)
print(set1-set2)#elements in 1 but not in 2
print(set1|set2)#union
print(set1&set2)#intersection
print(set1^set2)#elements not in common