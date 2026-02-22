import random
secret_num=random.randint(1,100)
guess=None
attempts=0
while guess != secret_num:
    guess=int(input("Enter your guess:"))
    attempts+=1
    if guess < secret_num:
        print("Too low! Try again.")
    elif guess > secret_num:
        print("Too high! Try again.")
    else:
        print("Congrats!. You guessed it correctly after ",attempts,"attempts")