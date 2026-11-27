
import random


secret_number = random.randint(1, 100)
print("Secret number is:", secret_number)

guess_count = 0

print("===== NUMBER GUESSING GAME =====")
print("Guess a number between 1 and 100")


while True:
   
    guess = int(input("\nEnter your guess: "))

    guess_count = guess_count + 1
   
    if guess < secret_number:
        print("Too Low!")

    elif guess > secret_number:
        print("Too High!")

    else:
        print("Congratulations! You guessed it!")
        break

print("\nYou guessed the secret number in",
      guess_count, "moves.")
