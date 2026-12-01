# AI Log:# AI Log: Tool - Claude
#
# What I asked:
# - Help understanding the task and finding the bugs in the receipt script.
# - Why `str = "receipt"` is a problem and what name to use instead.
# - Why `"Item: " + {item}` gave "TypeError: can only concatenate str (not "set") to str".
# - To check my final version.
#
# What the AI did:
# - Pointed out the five problems: shadowed built-in str, price as a string,
# - Explained that {item} outside an f-string is a set, and that {} works only
#   inside f"...". Suggested two fixes: an f-string or str() with +.
# - Confirmed my final code prints the expected output.


# Task. Debug someone else's receipt script. This script is supposed to print an item name in upper case, the quantity, the total and the average price. It does not. Find and fix five problems, then write a short report: for each one — the line, the message you saw, and what was wrong.


name = "receipt"
item = "coffee"
price = 45.5
quantity = 3

item = item.upper()
print("Item: " + item + ", quantity: " + str(quantity))

total = price * quantity
print("Total: " + str(total) + " UAH")
print(f"Average: {total / quantity:.2f}")


# Expected output after  fix:

# Item: COFFEE, quantity: 3
# Total: 136.5 UAH
# Average: 45.50
