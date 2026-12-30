# Завдання 1 — Одне й те саме завдання двічі
# Крок A, без менеджера контексту. Написати функцію create_file(file_name="myfile.txt"), яка відкриває файл для запису, записує Hello file world!його та закриває з явним значенням close(). Написати функцію read_file(file_name="myfile.txt"), яка відкриває файл, повертає його вміст у вигляді рядка та закриває його. Викликати обидві функції.
# Крок B, з менеджером контексту. Перепишіть обидві функції, використовуючи with. Збережіть обидві версії, названну create_file_v2та read_file_v2.
# Запустіть скрипт з терміналу. У коментарі напишіть відповідь: у якій папці myfile.txtз'явилося змінене і чому? Потім передайте ім'я файлу, яке містить назву папки та описує, що змінилося.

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


# Крок A, без менеджера контексту
create_file()
print(read_file())

# Крок B, з менеджером контексту
create_file_v2()
print(read_file_v2())


# Файл myfile.txt з'являється у поточній робочій директорії