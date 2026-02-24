import random

num=random.randint(1,20)

while True:
    g=int(input("Guess: "))
    if g==num:
        print("Correct!")
        break
    else:
        print("Try again")
