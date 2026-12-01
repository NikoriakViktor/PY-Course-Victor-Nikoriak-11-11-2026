# AI log: використав AI для перевірки виконання

end_game = False
first_num = 1
last_num = 9
in_val = ""
val = ""
val_X = "X"
val_O = "O"
game_board = [" "] * 9

try_count = 0
win_field = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)
result_str = ""

while not end_game:
    in_val = input(f"Enter a number between {first_num} and {last_num}: ").strip()
    if not in_val.isdigit():
        print("You entered not digital value! Try again.")
        continue
    elif not first_num <= int(in_val) <= last_num:
        print("You entered an incorrect number! Try again.")
        continue
    elif game_board[int(in_val) - 1] != " ":
        print(f"The cell # {in_val} is already occupied! Try again.")
        continue

    if try_count % 2 == 0:
        val = val_X
    else:
        val = val_O
    game_board[int(in_val) - 1] = val
    try_count += 1

    i = 0
    while i < len(win_field):
        if (game_board[win_field[i][0]] == game_board[win_field[i][1]] == game_board[win_field[i][2]] == val):
            result_str = f"Player {'one' if val == val_X else 'two'} won!"
            break
        i += 1

    print(f"[{game_board[0]}]", f"[{game_board[1]}]", f"[{game_board[2]}]", sep=" ")
    print(f"[{game_board[3]}]", f"[{game_board[4]}]", f"[{game_board[5]}]", sep=" ")
    print(f"[{game_board[6]}]", f"[{game_board[7]}]", f"[{game_board[8]}]", sep=" ", end="\n" + "-" * 12 + "\n")

    if result_str or " " not in game_board:
        print(f"Game over! {result_str if result_str != '' else 'All cells are filled.'}")
        end_game = True