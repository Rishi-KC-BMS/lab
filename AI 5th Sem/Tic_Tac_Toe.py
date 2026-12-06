#Pseudo Code
"""
BEGIN

    Initialize board[3][3] with empty spaces
    currentPlayer ← 'X'
    moves ← 0

    WHILE moves < 9 DO

        Display board

        PRINT "Enter row and column for", currentPlayer
        INPUT row, col

        IF row or col is out of bounds THEN
            PRINT "Invalid position"
            CONTINUE
        END IF

        IF board[row][col] is not empty THEN
            PRINT "Position already occupied"
            CONTINUE
        END IF

        board[row][col] ← currentPlayer
        moves ← moves + 1

        IF CheckWinner(board, currentPlayer) THEN
            Display board
            PRINT currentPlayer, "wins the game"
            RETURN
        END IF

        IF currentPlayer = 'X' THEN
            currentPlayer ← 'O'
        ELSE
            currentPlayer ← 'X'
        END IF

    END WHILE

    Display board
    PRINT "Game ends in a draw"

END


FUNCTION CheckWinner(board, player)

    FOR i ← 0 TO 2 DO

        IF board[i][0] = board[i][1] = board[i][2] = player THEN
            RETURN TRUE
        END IF

        IF board[0][i] = board[1][i] = board[2][i] = player THEN
            RETURN TRUE
        END IF

    END FOR

    IF board[0][0] = board[1][1] = board[2][2] = player THEN
        RETURN TRUE
    END IF

    IF board[0][2] = board[1][1] = board[2][0] = player THEN
        RETURN TRUE
    END IF

    RETURN FALSE

END FUNCTION

"""

# Actual Code 

import random

board = [" "] * 9

human = input("Choose X or O: ").upper()

if human == "X":
    computer = "O"
else:
    computer = "X"


def display():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()


def win(x):

    if (board[0] == x and board[1] == x and board[2] == x) or \
       (board[3] == x and board[4] == x and board[5] == x) or \
       (board[6] == x and board[7] == x and board[8] == x) or \
       (board[0] == x and board[3] == x and board[6] == x) or \
       (board[1] == x and board[4] == x and board[7] == x) or \
       (board[2] == x and board[5] == x and board[8] == x) or \
       (board[0] == x and board[4] == x and board[8] == x) or \
       (board[2] == x and board[4] == x and board[6] == x):

        return True

    return False


def computerChoice():

    for i in range(9):

        if board[i] == " ":

            board[i] = computer

            if win(computer):
                board[i] = " "
                return i

            board[i] = " "

    for i in range(9):

        if board[i] == " ":

            board[i] = human

            if win(human):
                board[i] = " "
                return i

            board[i] = " "

    while True:

        pos = random.randint(0, 8)

        if board[pos] == " ":
            return pos


for turn in range(9):

    display()

    if turn % 2 == 0:

        while True:

            position = int(input("Enter position (1-9): ")) - 1

            if board[position] == " ":
                board[position] = human
                break

            else:
                print("Position already occupied! Try again.")

        if win(human):
            display()
            print("Human Wins!")
            break

    else:

        pos= computerChoice()

        board[pos] = computer

        print("Computer chose:", pos + 1)

        if win(computer):
            display()
            print("Computer Wins!")
            break

else:

    display()
    print("Game is a Draw!")