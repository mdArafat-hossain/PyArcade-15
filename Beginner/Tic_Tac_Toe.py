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

#main
board()
for i in range(4):
    print("Player 1 turn")
    player1 = input_validation("Enter Position (1 to 9) : ") - 1
    values[player1] = "X"
    repetition.append(player1 + 1)
    board()

    print("Player 2 turn")
    player2 = input_validation("Enter Position (1 to 9) : ") - 1
    values[player2] = "O"
    repetition.append(player2 + 1)
    board()
else:
    print("Draw")