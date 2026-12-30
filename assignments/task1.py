# Завдання 1. Напишіть функцію oops, яка явно викликає IndexError.
# Напишіть іншу функцію, яка викликає oops всередині try/ except та перехоплює цю помилку. Потім змініть
# її oops на raise KeyError та запустіть програму знову без зміни обробника. Поясніть у коментарі, що сталося і чому.

def ops():
    raise IndexError

def left_func():
    try:
        ops()
    except IndexError:
        print('IndexError у left_func()')

# Перший запуск: перехоплюється IndexError

left_func()

# Змінюємо ops на raise KeyError
def ops():
    raise KeyError("Відсутній ключ")

# left_func() щоразу викликає поточну версію oops(), тому спрацювала нова
# з KeyError. Але обробник у left_func() чекає лише IndexError, тому він
# пропускає KeyError повз себе, і програма зупиняється з помилкою.

left_func()

