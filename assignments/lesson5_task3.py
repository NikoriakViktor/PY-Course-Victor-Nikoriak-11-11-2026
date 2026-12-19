import random
first_list = []
second_list = []
result = []
i = 0
while i < 10:
    first_list.append(random.randint(1, 10))
    second_list.append(random.randint(1, 10))
    i += 1
print("1st list:", first_list)
print("2nd list:", second_list)

i=0
while i < len(first_list):
    number = first_list[i]
    if number in second_list and number not in result:
        result.append(number)
    i += 1
print("Result:", result)

# 1st list: [10, 9, 10, 4, 5, 10, 9, 2, 9, 1]
# 2nd list: [4, 1, 4, 8, 7, 4, 10, 5, 6, 1]
# Expected: 4, 1, 10, 5
# Result: [10, 4, 5, 1]

#AI log: explained to me the task; checked my code