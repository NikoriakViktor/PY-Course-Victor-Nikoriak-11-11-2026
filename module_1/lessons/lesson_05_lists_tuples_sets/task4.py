# AI log: none

import random

numbers = []
i = 0
while i < 10:
    numbers.append(random.randint(1, 5))
    i += 1

unique_numbers = []
i = 0
while i < len(numbers):
    if numbers[i] not in unique_numbers:
        unique_numbers.append(numbers[i])
    i += 1

print("All numbers:", numbers)
print("Unique numbers:", unique_numbers)

# AttributeError: 'NoneType' object has no attribute 'append'
# fix: remove assignment of the result of .append()

# AttributeError: 'dict' object has no attribute 'add'
# fix: unique_numbers is assigned with dictionary initializer, swtich it to a list

# AttributeError: 'list' object has no attribute 'add'
# list doesn't have an add method, switch it to append

# the script doesn't have any more errors, but the result is not a list of unique numbers
# fix: add condition to check if item is already in list