# Завдання 5. Хрестики-нулики в консолі
#
# Напишіть гру в хрестики-нулики для двох гравців.
#
# Зберігайте ігрове поле у ​​вигляді списку з 9 клітинок, кожна з яких містить " "на початку. Гравці вводять номер клітинки від 1 до 9 за допомогою input().
# Після кожного ходу роздрукуйте дошку у три рядки.
# Якщо введено не число від 1 до 9 або комірка вже зайнята, виведіть повідомлення та запитайте ще раз.
# Зберігайте 8 виграшних рядків у вигляді списку кортежів: (0, 1, 2), (3, 4, 5)і так далі. Після кожного ходу перевіряйте їх за допомогою whileциклу.
# Зупинити, коли гравець виграє або всі 9 клітинок заповнені, та вивести результат.
# У верхній частині файлу додайте коментар, який пояснює, чому дошка є списком, тоді як кожен виграшний рядок є кортежем.



# Дошка реалізована як список (list), оскільки під час гри її елементи постійно змінюються
# (порожні клітинки замінюються на "X" або "O").
# Кожен виграшний рядок реалізований як кортеж (tuple), оскільки набір індексів
# виграшної лінії фіксований і не змінюється протягом усієї гри.

board = [" "] * 9

winning_lines = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


def print_board(cells):
    print(f"{cells[0]} | {cells[1]} | {cells[2]}")
    print("--+---+--")
    print(f"{cells[3]} | {cells[4]} | {cells[5]}")
    print("--+---+--")
    print(f"{cells[6]} | {cells[7]} | {cells[8]}")


current_player = "X"
game_over = False

while not game_over:
    valid_move = False
    cell_index = -1

    while not valid_move:
        raw_input = input(f"Гравець {current_player}, введіть номер клітинки (1-9): ").strip()

        if not raw_input.isdigit():
            print("Помилка: введіть ціле число від 1 до 9.")
            continue

        cell_number = int(raw_input)
        if cell_number < 1 or cell_number > 9:
            print("Помилка: число має бути в межах від 1 до 9.")
            continue

        cell_index = cell_number - 1
        if board[cell_index] != " ":
            print("Ця клітинка вже зайнята. Оберіть іншу.")
            continue

        valid_move = True

    board[cell_index] = current_player
    print_board(board)

    line_idx = 0
    while line_idx < len(winning_lines):
        a, b, c = winning_lines[line_idx]
        if board[a] == current_player and board[b] == current_player and board[c] == current_player:
            print(f"Переміг гравець {current_player}!")
            game_over = True
            break
        line_idx += 1

    if not game_over and " " not in board:
        print("Нічия! Усі клітинки заповнені.")
        game_over = True

    if not game_over:
        current_player = "O" if current_player == "X" else "X"