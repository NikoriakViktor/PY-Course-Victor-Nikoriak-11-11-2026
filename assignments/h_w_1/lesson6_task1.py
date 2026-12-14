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

# Oranges cost 32*1.5 = 48.
# Total: 24+0+48+45 = 117

total = 0
for item, quantity in stock.items():
    total += quantity*prices[item]
    print(total)

#AI log: used to check my  code.