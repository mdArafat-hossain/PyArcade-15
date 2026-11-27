# Quiz Game

import json
from pathlib import Path
from random import choice

print("Welcome to Quiz Game!".center(50))

# Constants
ans_validation = ["a", "b", "c", "d"]
repetition = []
points = 0
# Load JSON database
BASE_DIR = Path(__file__).resolve().parent.parent
JSON_FILE = BASE_DIR / "DataBase" / "Quiz.json"

#open json file & decode the file using UTF-8 to avoid default encoding mismatches
with open(JSON_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

# Input validation
while True:
    try:
        rounds = int(input("How many rounds do you want to play? : "))

        if rounds <= 0:
            print("Please enter a number greater than 0.")
            continue

        if rounds > len(data["questions"]):
            print("Not enough questions available!")
            continue

        break

    except ValueError:
        print("Invalid input. Please enter a valid integer.")

# Select random questions
questions = data["questions"]

while rounds > 0:
    quiz = choice(questions)

    if quiz in repetition:
        continue

    # Display question and options
    print("\n" + quiz["question"])

    for option in quiz["options"]:
        print(option)

    # Take and validate user input
    while True:
        ans = input("\nAnswer: ").lower().strip()

        if ans in ans_validation:
            break

        print("Invalid input! Please enter a, b, c, or d.")

    # Check answer
    correct_answer = quiz["answer"]

    if ans == correct_answer[0].lower():
        print("Correct Answer!")
        points += 10
    else:
        print("Wrong Answer!")
        print(f"The correct answer is {correct_answer}")
        points -= 5

    # Update repetition list and rounds
    repetition.append(quiz)
    rounds -= 1
if points > 0:
    print(f"Total Points : {points}")
else:
    print("Total Points : 0")