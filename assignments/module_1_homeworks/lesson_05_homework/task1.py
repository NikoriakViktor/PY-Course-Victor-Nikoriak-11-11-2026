# AI log: none

import random

i = 0
begin_num = 1
end_num = 99
num_list = []
max_num = begin_num - 1 

while i < 10:
    num = random.randint(begin_num, end_num)
    num_list += [num]    
    i += 1

print(num_list)  

i = 0
while i < len(num_list):
    if max_num < num_list[i]:
        max_num = num_list[i]
    # Trace
    if (i+1)%3 == 0 and i>0:
        print(f"Step {i+1}: current largest number is {max_num}")
    i += 1

print(f"Largest number of list: {max_num}")    