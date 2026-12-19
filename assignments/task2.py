# Завдання 3.
# Звичайні числа без дублікатів
# Згенеруйте два списки  first_list та second_list, кожен з яких містить 10 випадкових цілих чисел від 1 до 10.
# Створіть третій список, що містить цілі числа з обох списків, без дублікатів, та виведіть його.
# Використовуйте лише whileцикл та randomмодуль для генерації чисел.
# Запустіть програму один раз і скопіюйте обидва згенеровані списки в коментар.
# Під ними напишіть від руки, які числа мають бути в результаті. Порівняйте це з тим, що надрукувала ваша програма.

import random

first_list = []
second_list = []

while len(first_list) < 10:
    first_list.append(random.randint(1, 10))

while len(second_list) < 10:
    second_list.append(random.randint(1, 10))

# Зафіксовані списки після одного запуску:
# first_list = [2, 1, 5, 4, 4, 3, 2, 2, 10, 4]
# second_list = [2, 5, 2, 8, 7, 5, 1, 8, 9, 1]
#
# Очікувані унікальні:
# з first_list: 2, 1, 5, 4, 3, 10
# з second_list: 8, 7, 9
# Очікуваний результат: [2, 1, 5, 4, 3, 10, 8, 7, 9]
# print(first_list)
# print(second_list)

combined_list = []
index = 0

while index < len(first_list):
    if first_list[index] not in combined_list:
        combined_list.append(first_list[index])
    index += 1

index = 0

while index < len(second_list):
    if second_list[index] not in combined_list:
        combined_list.append(second_list[index])
    index += 1

print(combined_list)

# Завдання 4

import random

numbers = []
i = 0
while i < 10:
    numbers.append(random.randint(1, 5)) # у вихідному коді відбувалось присвоєння numbers
                                               # до методу append, цей метод одрзу дописує елемент в кінець списку
                                                # і нічого не повертає, тобто повертає None
    i += 1

unique_numbers = set() # було не правильне створення множини
i = 0
while i < len(numbers):
    unique_numbers.add(numbers[i])
    i += 1

print("All numbers:", numbers)
print("Unique numbers:", unique_numbers)