import random
number = random.randint(1,50)
attempts = 5
print("Welcome to your Number Guessing Game")

print("you have 5 chances.")

while attempts > 0:
    guess = int(input("Enter guess(1-50):"))
    if guess == number:
        print("guess is correct")
        break
    elif guess < number:
        print("guess is to low")
    else:
        print("guses is to high")

if attempts == 0:
    print("you lost!, the number was:",number)            