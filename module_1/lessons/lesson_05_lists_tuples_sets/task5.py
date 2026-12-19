# AI log: 
# 1) asked how to clear terminal, so I can redraw board on each turn
# 2) asked to check the solution, found and fixed issues:
#    a) player could override opponent's move
#    a) simplified full board detection for the tie check (while loop replaced with simple in check)

# the board is list, because it is mutable game data, which is meant to be changed during the game
# winnning rows are defined sets, so immutable tuples suit well here

import os
from typing import NamedTuple

class Player(NamedTuple):
    id: int
    sign: str

x_sign = 'X'
o_sign = 'O'
empty_cell = ' '

player_1 = Player(1, x_sign)
player_2 = Player(2, o_sign)

board = [empty_cell, empty_cell, empty_cell, empty_cell, empty_cell, empty_cell, empty_cell, empty_cell, empty_cell]
winning_lines = [
    # rows
    (0, 1, 2), 
    (3, 4, 5), 
    (6, 7, 8),
     
    # cols
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),

    # diags
    (0, 4, 8),
    (2, 4, 6)
]

move_idx = 0
is_win = False
is_tie = False

while not (is_win or is_tie):
    # clear the terminal
    os.system('cls')
    # ---

    # print the board
    print_board_idx = 0

    while print_board_idx < len(board):
        current_cell = board[print_board_idx]
        print(f'| {current_cell} |', end='')

        if print_board_idx != 0 and (print_board_idx + 1) % 3 == 0:
            print()

        print_board_idx += 1

    print('\n\n')
    # ---

    # process player turn input
    current_player = player_1
    if move_idx % 2 != 0:
        current_player = player_2

    while True:
        move_input = input(f'Enter Player {current_player.id} move (1-9): ').strip()

        if not move_input.isdecimal():
            print('Entered value is not a number')
            continue

        player_move = int(move_input)

        if player_move < 0 or player_move >= len(board):
            print('Entered value is not a correct board position')
            continue

        if board[player_move] != empty_cell:
            print('Entered position is not empty')
            continue

        break

    board[player_move] = current_player.sign
    # ---

    # check win condition
    win_line_idx = 0

    while win_line_idx < len(winning_lines):
        current_line = winning_lines[win_line_idx]

        if board[current_line[0]] == board[current_line[1]] == board[current_line[2]] != empty_cell:
            is_win = True
            winner = current_player.id

            print(f'Game over! Player {winner} won!')

        win_line_idx += 1

    is_full = empty_cell not in board
    if is_full and not is_win:
        is_tie = True
        print('Game over! It`s a tie!')
        
    # ---

    move_idx += 1