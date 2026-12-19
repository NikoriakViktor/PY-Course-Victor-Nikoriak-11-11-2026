# AI log: none for the implementation, but asked LLM to check my solution (solution was right, the only issue was that I forgot to check and print max())

import random
from datetime import datetime

length = 10
numbers = []

while len(numbers) < length:
    numbers.append(random.randint(0, 1000))

print(f'random numbers - {numbers}')

idx = 1
greatest = numbers[0]

while idx < len(numbers):
    if numbers[idx] > greatest:
        greatest = numbers[idx]

    idx += 1

print(f'{greatest=}')
print(f'max()={max(numbers)}')

# Trace: 
# random numbers - [256, 137, 312, 427, 206, 345, 781, 543, 862, 619]
# greatest = 834
# ---
# 1: 256 > 256 = False -> greatest = 256
# 2: 137 > 256 = False -> greatest = 256
# 3: 312 > 256 = True -> greatest = 312

# Note - as I was writing trace, I've realised that starting from 0 is reduntant for this implementation,
# since we had first element assigned before the loop
#
# after changing initial idx to 1 trace would look like this:

# Trace: 
# random numbers - [256, 137, 312, 427, 206, 345, 781, 543, 862, 619]
# greatest = 834
# ---
# 1: 137 > 256 = False -> greatest = 256
# 2: 312 > 256 = True -> greatest = 312
# 3: 427 > 312 = True -> greatest = 427