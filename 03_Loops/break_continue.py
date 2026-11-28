#skiping multiple of 3
for i in range(11):
    if i%3!=0:
        print(i)
#by using continue
for i in range(11):
    if i%3==0:
        continue#it skips the condition in if statement
    print(i)
#break to stop the iteration
for i in range(11):
    if i>4:
        break#it skips the condition in if statement al well as stop the iteration doesnt print the nxt value
    print(i)

#trivia
for num in range(10):
    if num%3==0:
        continue
    if num==8:
        break
    print(num)