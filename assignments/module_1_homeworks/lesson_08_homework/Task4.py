# AI log: used for checking the code for errors and improvements 

import random

SIZE = 8
BOMBS = 10

# Bombs: a set of (row, col) tuples, so one cell cannot get two bombs
def create_bombs(size, count = 10):
    bombs = set()
    while len(bombs) < count:
        bombs.add((random.randint(0, size - 1), random.randint(0, size - 1)))
    return bombs    

def count_around(bombs, row, col):
    around = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if (row + dr, col + dc) in bombs:
                around += 1
    return around                

# How many bombs touch each safe cell: {(row, col): count}
def count_around_dict(size, bombs):
    counts = {}
    for row in range(size):
        for col in range(size):
            if (row, col) in bombs:
                continue
            counts[(row, col)] = count_around(bombs=bombs, row=row, col=col)
    return counts

# The board the player sees. Every row must be a NEW list:
# [["."] * SIZE] * SIZE would repeat one and the same row 8 times
def create_board(size):
    hidden = [["." for col in range(size)] for row in range(size)]
    return hidden

def print_board(board):
    print("   0 1 2 3 4 5 6 7")
    for row in range(len(board)):
        line = str(row) + " "
        for cell in board[row]:
            line += " " + cell
        print(line)    

def read_move(board, size):
    while True:
        answer = input("Row and column, for example 3 5: ").split()
        if len(answer) != 2 or not answer[0].isdigit() or not answer[1].isdigit():
            print("Type two numbers from 0 to 7")
            continue
        row, col = int(answer[0]), int(answer[1])        
        if row >= size or col >= size:
            print("This cell is outside the board")
            continue
        if board[row][col] != ".":
            print("This cell is already open")
            continue
        return row, col

bombs = create_bombs(size = SIZE, count = BOMBS)
counts = count_around_dict(size = SIZE, bombs = bombs)
hidden = create_board(size = SIZE)

opened = 0

while opened < SIZE * SIZE - BOMBS:
    print_board(board = hidden)
    
    row, col = read_move(board = hidden, size = SIZE)

    if (row, col) in bombs:
        print("Boom! Game over.")
        break
    
    hidden[row][col] = str(counts[(row, col)])
    opened += 1
else:
    print("You win!")

# Show where the bombs were
for row, col in bombs:
    hidden[row][col] = "*"
print_board(board = hidden)    