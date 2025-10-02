#while demo
import random

magic = random.randint(1,100)
ans = int(input("Guess the number between 1 and 100"))
while ans != magic:
    if ans > magic:
        print("number is too high ")
    elif ans < magic:
        print("number is too low ")
    ans = int(input("Guess the number between 1 and 100:"))

else:
    print("you guessed the number! thanks for playing")