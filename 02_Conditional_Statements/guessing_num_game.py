import random
lowest_num=0
highest_num=100
answer=random.randint(lowest_num,highest_num)
guesses=0
is_running=True
print("Python Number Guessing Game")
print(f"Enter number between {lowest_num} to {highest_num}")
while is_running:
    guess=input("Enter a Number:")
    if guess.isdigit():
        guess=int(guess)
        guesses+=1
        if guess<lowest_num or guess>highest_num:
            print("number out of range")
            print(f"Enter number between {lowest_num} to {highest_num}")
        elif guess<answer:
            print("too lowest")
        elif guess>answer:
            print("too highest")
        else:
            print(f"Correct! The Answer was {answer}")
            print(f"Number of guesses : {guesses}")
            is_running=False
    else:
        print("invalid number")
        print(f"Enter number between {lowest_num} to {highest_num}")