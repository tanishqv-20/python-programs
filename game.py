import random 
number = random.randint(1,10)
print("Guess a number between 1 to 10")
guess = 0
while guess != number:
    guess = int(input("Enter your guesss:"))
    if guess > number:
        print("Too High!:")
    elif guess < number:
        print("Too Low!")
    else:
        print("Congratulations! You Won!")  

