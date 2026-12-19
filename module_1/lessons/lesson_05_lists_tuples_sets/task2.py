# AI log: asked LLM to explain math part of the task without any implementation, asked to check the solution (no issues)

max_number = 100
number = 1
numbers = []

while number <= max_number:
    numbers.append(number)
    number += 1

print(f'Initial numbers: \n{numbers}')

filtered = []

idx = 0
while idx < len(numbers):
    current = numbers[idx]

    if current % 7 == 0 and current % 5 != 0:
        filtered.append(current)

    idx += 1

print()
print(f'Filtered numbers: \n{filtered}')

# first 3 numbers I expect: 7, 14, 21
# 35 is not on the list, since its a multiple of 5