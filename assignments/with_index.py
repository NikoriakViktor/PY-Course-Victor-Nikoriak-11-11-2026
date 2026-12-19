# Завдання 1 — with_index
# Створіть власну реалізацію вбудованої функції enumerateз назвою with_index.
# Функція приймає два параметри:
# iterable— ітерабельний об'єкт для обробки;
# start— початковий індекс зі значенням за замовчуванням 0.
# Запишіть це як функцію-генератор з yield.
# Порада: див. документацію до enumerateфункції.
# Частина, стійка до ШІ: перед запуском коду напишіть коментарі, які передбачають,
# що print(with_index("abc", 1))та як print(list(with_index("abc", 1)))буде показано.
# Поясніть одним реченням, чому результати відрізняються.

def with_index(iterable, start = 0):
    counter = start
    for i in iterable:
        yield counter, i
        counter += 1

# Очікуваний вивід для print(with_index("abc", 1)):
# <generator object with_index at 0x...>

# Очікуваний вивід для print(list(with_index("abc", 1))):
# [(1, 'a'), (2, 'b'), (3, 'c')]

print(with_index("abc", 1))
print(list(with_index("abc", 1)))


