
# Expected first numbers: 7, 14, 21.
# 35 is not in the list because it is divisible by both 7 and 5.
numbers = []
i = 1
while i <= 100:
    numbers.append(i)
    i += 1
result = []
i = 0
while i < len(numbers):
    if numbers[i] % 7 == 0 and numbers[i] % 5 != 0:
        result.append(numbers[i])
    i += 1
print(result)

#AI log: explained to me the task; checked my code