import random
numbers = []
i = 0
while i < 10:
    numbers.append(random.randint(1, 100))
    i += 1
print(numbers)

largest = numbers[0]
i = 1
while i < len(numbers):
    if numbers[i] > largest:
        largest = numbers[i]
    i += 1

print("Largest:", largest)
print("Check with max():", max(numbers))

# Trace:
# 1 Largest: 90
# 2 Largest: 78
# 3 Largest: 85

# AI log: explained to me the task; checked my code