import random


def diff_level():

    while True:
        difficulty = input("Enter Your Choice: ")

        if difficulty.lower() == "easy" or difficulty == "1":
            return 10

        elif difficulty.lower() == "medium" or difficulty == "2":
            return 7

        elif difficulty.lower() == "hard" or difficulty == "3":
            return 5

        else:
            print("Please Enter A Valid Choice...")


def game():

    print('''======= The Number Guessing Game =======''')

    print('''\nWelcome to the Number Guessing Game!
I am thinking of a number between 1 and 100.''')

    print('''\nPlease Select the Difficulty Level
(1) - Easy (10 Choices)
(2) - Medium (7 Choices)
(3) - Hard (5 Choices)
''')

    lives = diff_level()
    tries = 1

    print(f"\nGreat! Now you have {lives} Choices")

    secret = random.randint(1, 100)

    guess = input("\nMake a Guess: ")

    while True:
        if guess.isdigit():
            guess = int(guess)

            if guess < 1 or guess > 100:
                print("Please Enter A Number Between 1 and 100")
                guess = input("\nMake a Guess: ")
                continue

            if guess == secret:
                print(f"\nCongratulations! You Guessed The Number Correctly in {tries} Guesses")
                break

            elif guess < secret:
                lives -= 1
                print(f"\nToo Low! The Number is Greater Than {guess}")

            elif guess > secret:
                lives -= 1
                print(f"\nToo High! The Number is Less Than {guess}")

            if lives == 0:
                print(f'''\nYou Have No More Lives Left!
The Number Was {secret}''')
                break

            tries += 1
            guess = input("\nMake a Guess: ")

        else:
            print("Please Enter A Valid Number...")
            guess = input("\nMake a Guess: ")


while True:

    game()

    again = input("Want To Play Again? (Y / N) ")

    if again.lower() != "y":
        print("Thanks For Playing The Game.")
        break

