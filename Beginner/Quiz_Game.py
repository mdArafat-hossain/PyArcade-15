#Quiz Game
import json 
from pathlib import Path
from random import choice

ans_validation = ["a", "b", "c", "d"]
BASE_DIR = Path(__file__).resolve().parent.parent
json_file = BASE_DIR / "DataBase" / "Quiz.json"

with open(json_file, "r", encoding="utf-8") as file:
    data = json.load(file)

Quiz = data["questions"]
Quiz = choice(Quiz)

print(Quiz["question"])

for options in Quiz["options"]:
    print(options, end = " ")

ans = input("Answer: ").lower().strip()

while True:
    if ans not in ans_validation:
        ans = input("Enter a valid answer : ").lower().strip()
    else: 
        break

if ans in Quiz["answer"]:
   print("Correct Answer")
else:
    for option in Quiz["options"]:
        if option.startswith(Quiz["answer"]):
            print(f"Wrong answer. The right answer is {option}")