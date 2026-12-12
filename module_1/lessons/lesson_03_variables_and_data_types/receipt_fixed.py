# AI log: none

receipt = "receipt"
item = "coffee"
price = 45.5
quantity = 3

item = item.upper()
print("Item: " + item + ", quantity: " + str(quantity))

total = price * quantity
print("Total: " + str(total) + " UAH")
print(f"Average: {total / quantity:.2f}")


# execution err 1: line 7
# print("Item: " + item + ", quantity: " + quantity)
#       ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^~~~~~~~~~
# TypeError: can only concatenate str (not "int") to str
# 
# fix: cast int to str so it can be concatenated

# execution err 2: line 7
# print("Item: " + item + ", quantity: " + str(quantity))
#                                          ~~~^^^^^^^^^^
# TypeError: 'str' object is not callable
#
# fix: since the script has a variable defined with name str, built-in str function collided with it. Change var name to receipt

# execution err 3: line 13
#     print(f"Average: {total / quantity:.2f}")
#                       ~~~~~~^~~~~~~~~~
# TypeError: unsupported operand type(s) for /: 'str' and 'int'
#
# fix: since price is a string, total will be a string as well repeated quantity (3) times. 
# I changed price var definition to float

# execution err 4: line 12
#     print("Total: " + total + " UAH")
#           ~~~~~~~~~~^~~~~~~
# TypeError: can only concatenate str (not "float") to str
#
# fix: since I'd changed price to a float, concatenation in the first print fails
# I added cast to str in that print

# logic err 5:
# printed output:
# Item: coffee, quantity: 3
# Total: 136.5 UAH
# Average: 45.50
#
# expected output:
# Item: COFFEE, quantity: 3
# Total: 136.5 UAH
# Average: 45.50
#
# fix: since item name has to be uppercase, I checked that initial script had str.upper() call, but the result was never assigned, so print was still lowercase
# I added assignment of the .upper() result