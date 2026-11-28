#while if the condition true then it prints
#1)rosy brak! 5 times 
#2)rosy brak brak brak brak!(nested while)
#3)all the lines look like an above
i=1
while i<=5:
    print("rosy bark!")
    i+=1#stop the o/p
print(i)
#only 1 line is going for loog...bcoz of the decalration of j is in the out of the loop
#j value is already 4 in the last loop so it doesnt take
i=1
j=1
while i<=5:
    print(" rosy",end="")#end for avoiding next line
    while j<=4:
        print(" bark",end=" ")
        j+=1
    i+=1#stop the o/p
    print()
#applying for all loops
i=1
while i<=5:
    print("rosy",end=" ")
    j=1
    while j<=4:
        print("bark",end=" ")
        j+=1
    print()
    i+=1#stop the o/p

