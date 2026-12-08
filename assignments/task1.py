# Завдання 1. Функція всередині функції. Напишіть програму на Python для доступу до функції всередині функції
# (Поради: використовуйте function, яка повертає іншу функцію). Перед запуском напишіть у коментарях,
# що виводить кожен із цих рядків: print(get_greeter())та print(get_greeter()("Olena")),
# де get_greeter — це ваша зовнішня функція. Поясніть одним реченням, чому результати відрізняються.


# Очікуваний вивід print(get_greeter()):
# <function get_greeter.<locals>.greet at 0x...> (посилання на об'єкт внутрішньої функції greet, а не її результат)
#
# Очікуваний вивід print(get_greeter()("Olena")):
# Olena (результат виклику повернутої внутрішньої функції з аргументом "Olena")

def get_greeter():
    def greet(name):
        return name

    return greet

print(get_greeter())
print(get_greeter()("Olena"))

# Напишіть декоратор, який виводить функцію з переданими їй аргументами.
# ПРИМІТКА! Він має виводити функцію, а не результат її виконання!
# Наприклад: "додавання викликане з 4, 5" "test_some2 викликане з 2, b='y', c='e'"

from functools import wraps

# Очікуваний вивід print(add(4, 5)):
# add викликане з 4, 5
# 9

# Очікуваний вивід print(add.__name__):
# Без @wraps(func): wrapper
# З @wraps(func): add


def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        args_repr = [repr(a) for a in args]
        kwargs_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
        signature = ", ".join(args_repr + kwargs_repr)
        print(f"{func.__name__} викликане з {signature}")
        return func(*args, **kwargs)

    return wrapper


@logger
def add(x, y):
    return x + y


@logger
def square_all(*args):
    return [arg ** 2 for arg in args]


@logger
def some2(a, b, c):
    return a


print(add(4, 5))
print(square_all(1, 2, 3))
print(some2(2, b='y', c='e'))
print(add.__name__)
