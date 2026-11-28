# Hangman Game
from wonderwords import RandomWord
from random import randint

print("Welcome to Hangman!".center(50, " "))

#generate a random word using wonderwords library
r = RandomWord()
word = r.word().lower()

given = randint(0, len(word) - 1)

attempts = 8 #fixed number of attempts

underline = []
guessed = [word[given]] #for keeping track of guessed letters and avoid repetition

for i in range(len(word)):
    underline.append("_")

underline[given] = word[given]
if len(word) > 7:
    while True:
        given2 = randint(0, len(word) - 1)
        if given2 != given:
            guessed = [word[given2]]
            for i in range(len(word)):
                if word[i] == word[given2]:
                 underline[i] = word[given2]
            break
            

while True:
    while attempts:

        #convert the list of underscores and guessed letters into a string for display
        result = "".join(underline)
        print(f"\nWord: {result}")

        user_input = input("Guess a letter: ").lower().strip() 
    
        #input validation to ensure the user enters a single letter and hasn't guessed it before
        if len(user_input) != 1 or not user_input.isalpha():
            print("Please enter a single letter!")
            continue

        if user_input in guessed:
            print("You already guessed that letter!")
            continue

        guessed.append(user_input)

        #check if the guessed letter is in the word and update the underline list accordingly
        if user_input in word:
            for i in range(len(word)):
                if word[i] == user_input:
                    underline[i] = user_input

        else:
            attempts -= 1
            print("Wrong guess!")
            print(f"Attempts left: {attempts}")

        if "_" not in underline:
            print(f"\nCongratulations! You've guessed the word: {word}")
            break
    else:
        print(f"\nGame over! The word was: {word}")

    #ask user if they want to play again
        exit_choice = input("\nDo you want to play again? (Press N to Exit): ").strip().lower()
        if exit_choice == 'n':
            print("Thank you for playing!\n")
            break
