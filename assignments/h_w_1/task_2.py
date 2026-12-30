# Завдання 2 — Рахування у власному модулі
# Візьміть те, що mymod.pyви написали в уроці 12. Додайте:
# count_lines(name)— відкриває файл і повертає кількість рядків за допомогою readlines();
# count_chars(name)— відкриває файл і повертає кількість символів, використовуючи read().
# Запустіть модуль на собі. Перевірте результат у wc -l -c mymod.pyтерміналі та вставте вивід як коментар поруч із вашим власним результатом.


def create_file(file_name="myfile.txt"):
    f = open(file_name, "w", encoding="utf-8")
    f.write("Hello file world!\n")
    f.close()


def read_file(file_name="myfile.txt"):
    f = open(file_name, "r", encoding="utf-8")
    i = f.read()
    f.close()
    return i


def create_file_v2(file_name="myfile.txt"):
    with open(file_name, "w", encoding="utf-8") as f:
        f.write("Hello file world!\n")


def read_file_v2(file_name="myfile.txt"):
    with open(file_name, "r", encoding="utf-8") as f:
        return f.read()


def count_lines(name):
    with open(name, "r", encoding="utf-8") as f:
        return len(f.readlines())


def count_chars(name):
    with open(name, "r", encoding="utf-8") as f:
        return len(f.read())


if __name__ == "__main__":
    # Крок A, без менеджера контексту
    create_file()
    print(read_file())

    # Крок B, з менеджером контексту
    create_file_v2()
    print(read_file_v2())

    # Самоперевірка модуля mymod.pyf0b75904c39ee4c956aa655fa5349ec094cd1bcb
    lines = count_lines("myfile.txt")
    chars = count_chars("myfile.txt")
    print(f"mymod.py -> lines: {lines}, chars: {chars}")
    # Очікуваний вивід:
    # Hello file world!
    #
    # Hello file world!
    #
    # mymod.py -> lines: 1, chars: 18