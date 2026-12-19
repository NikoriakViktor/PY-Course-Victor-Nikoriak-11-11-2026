# AI log: asked LLM to check the solution (no issues)

import random

length = 10

first_list = []
second_list = []
third_list = []

idx = 0

while idx < length:
    first = random.randint(1, 10)
    second = random.randint(1, 10)
    
    first_list.append(first)
    second_list.append(second)

    idx += 1

print(f'First list: {first_list}')
print(f'Second list: {second_list}')

idx = 0
while idx < len(first_list):
    current = first_list[idx]
    if current in second_list and current not in third_list:
        third_list.append(current)

    idx += 1

print(f'Third list: {third_list}')

# First list: [4, 8, 5, 2, 10, 2, 10, 5, 7, 9]
# Second list: [4, 7, 9, 9, 10, 2, 1, 6, 3, 5]
# prediction for the third list 4 5 2 10 7 9
# actual result: [4, 5, 2, 10, 7, 9]