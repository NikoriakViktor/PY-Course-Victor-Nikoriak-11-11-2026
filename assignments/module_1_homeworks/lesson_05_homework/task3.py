# AI log: none

import random

i = 0
begin_num = 1
end_num = 10
first_list = []
second_list = []
third_list = []

while i < 10:
    num = random.randint(begin_num, end_num)
    first_list += [num]    
    num = random.randint(begin_num, end_num)
    second_list += [num]    
    i += 1

third_list = sorted(list(set(first_list).intersection(set(second_list))))

print(first_list)  
print(second_list)
print(third_list)

# first_list  : [5, 5, 2, 10, 5, 1, 6, 1, 4, 7]
# second_list : [1, 1, 6, 9, 7, 7, 10, 5, 9, 7]
# the program must to return: [1, 5, 6, 7, 10]
