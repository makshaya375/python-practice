#multithreading=>used to perform multiple task concurrently
import threading
import time
def dog_walk(first):
    time.sleep(8)
    print(f"you finished walking {first} ")
def take_out_trash():
    time.sleep(2)
    print("you finish taking out the trash")
def get_mail():
    time.sleep(5)
    print("you finish getting a mail")
# dog_walk()
# take_out_trash()
# get_mail()
chore1=threading.Thread(target=dog_walk,args=("rosy",))
chore1.start()
chore2=threading.Thread(target=take_out_trash)
chore2.start()
chore3=threading.Thread(target=get_mail)
chore3.start()

chore1.join()
chore2.join()
chore3.join()
time.sleep(2)
print("all chores are completed")