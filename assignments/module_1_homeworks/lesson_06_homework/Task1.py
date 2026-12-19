# AI log: none
# total cost of orange will be 45

stock = {
    "banana": 6,
    "apple": 0,
    "orange": 32,
    "pear": 15
}

prices = {
    "banana": 4,
    "apple": 2,
    "orange": 1.5,
    "pear": 3
}

total_sum = 0

for item in stock:
    total_sum += stock[item] * prices[item]
    
print(f"Total cost: {total_sum}")