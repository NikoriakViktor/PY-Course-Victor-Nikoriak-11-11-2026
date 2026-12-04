import random

numbers = []
i = 0
while i < 10:
    numbers.append(random.randint(1, 5))
    i += 1
unique_numbers = set()
i = 0
while i < len(numbers):
    unique_numbers.add(numbers[i])
    i += 1

print("All numbers:", numbers)
print("Unique numbers:", unique_numbers)

# AttributeError: 'NoneType' object has no attribute 'append'
# IndentationError: unexpected indent
# AI log: didn't use.