#Tic Tac Toe

'''
1 | 2 | 3
---------
4 | 5 | 6
---------
7 | 8 | 9

1 = 2 = 3
1 = 4 = 7
1 = 5 = 9
2 = 5 = 8
3 = 6 = 9
3 = 5 = 7
4 = 5 = 6
7 = 8 = 9
'''
values = [" "," "," "," "," "," "," "," "," ",]
repetition = []
win = [
    [0, 1, 2],
    [0, 3, 6],
    [0, 4, 8],
    [1, 4, 7],
    [2, 5, 8],
    [2, 4, 6],
    [3, 4, 5],
    [6, 7, 8]    
]
#Tic Tac Toe Board
def board():

    print(" " + values[0] + " | " + values[1] + " | " + values[2])
    for i in range(10):
        if i == 3 or i == 7:
            print ("+", end="")
            continue
        print("-", end = "")

    print("\n " + values[3] + " | " + values[4] + " | " + values[5])
    for i in range(10):
        if i == 3 or i == 7:
            print ("+", end="")
            continue
        print("-", end = "")

    print("\n " + values[6] + " | " + values[7] + " | " + values[8])   

#input validation
def input_validation(value):
    while True:
        try:
            choice = int(input(value))
            if choice > 9 or choice <= 0:
                print("Enter a valid position (1 to 9)")
                continue
            if choice in repetition:
                print("Position Already Taken")
                continue
            return choice
        
        except ValueError:
            print("Invalid input. Please enter a valid position.")

#check winning Combination
def winning_combination():
    for combination in win:
        a, b, c = combination

        if values[a] == values[b] == values[c] and values[a] != " ":
            return True
    return False

#main
while True:
    player1_points = 0
    player2_points = 0
    turns = 0
    board()
    for i in range(5):
        print("Player 1 turn")
        player1 = input_validation("Enter Position (1 to 9) : ") - 1
        values[player1] = "X"
        repetition.append(player1 + 1)
        board()
        result = winning_combination()
        player1_points += 1
        turns += 1

        if not result and turns < 9:
            print("Player 2 turn")
            player2 = input_validation("Enter Position (1 to 9) : ") - 1
            values[player2] = "O"
            repetition.append(player2 + 1)
            board()
            result = winning_combination()
            player2_points += 1
            turns += 1

        if result:
            if player1_points > player2_points:
                print("Player 1 wins ")
                break
            else:
                print("Player 2 wins")
                break
    else:
        print("Draw")

    values = [" "," "," "," "," "," "," "," "," ",]
    repetition = [] 

    #exit choice
    exit_choice = input("\nPlay Again? (Press N to exit) : ").strip().lower()
    if (exit_choice == "n"):
        print("Thank you for playing!\n")
        break