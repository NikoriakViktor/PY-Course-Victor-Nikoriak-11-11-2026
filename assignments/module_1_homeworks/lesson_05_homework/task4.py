# AI log: none

# First error is -> AttributeError: 'NoneType' object has no attribute 'append'
# Fix of first error: method append() return None value because expression numbers = numbers.append(random.randint(1, 5)) was wrong
# Second error is -> AttributeError: 'dict' object has no attribute 'add'
# Fix of second error: expression unique_numbers = {} return empty dict none list
import random

numbers = []
i = 0
while i < 10:
    numbers.append(random.randint(1, 5))
    i += 1

unique_numbers = sorted(list(set(numbers)))

print("All numbers:", numbers)
print("Unique numbers:", unique_numbers)

