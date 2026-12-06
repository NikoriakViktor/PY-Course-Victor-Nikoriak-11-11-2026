# AI log: used AI for checking my decision
# I use a dict for cart because it is easier to store the items of fruit and their quantity.
stock = {
    "banana": 6,
    "apple": 9,
    "orange": 32,
    "pear": 15,
    "plum": 12,
    "grape": 33 
}

prices = {
    "banana": 4,
    "apple": 2,
    "orange": 1.5,
    "pear": 3,
    "plum": 4,
    "grape": 11.3
}

cart = {}
welcome_message = (
    f"Welcome to our fruit shop! In stock we have: {', '.join(stock.keys())}.\n"
    f"If you want to buy some fruit please enter 'yes' or 'no' to exit the shop.\n"                    
)
welcome_buying_message = (
    f"What fruit would you like to buy? \n"
    f"If you have finished shopping enter 'done'.\n"
)
welcome_input = input(welcome_message)

if welcome_input.strip().lower() == "no":
    print("Thank you for visiting our shop. Have a nice day!")
    exit()              

while True:
    input_fruit = input(welcome_buying_message).strip().lower()
    if input_fruit == "done":
        break
    elif input_fruit not in stock:
        print(f"That fruit is not in stock. Please choose from: {', '.join(stock.keys())}")
        continue

    while True:
        input_count = input(f"How many kilos of {input_fruit}s would you like to buy?\n").strip()
        if input_count.isdigit():
            input_count = int(input_count)
            if input_count > stock[input_fruit]:
                print(f"Sorry, we have only {stock[input_fruit]} kilos of {input_fruit}s.")
                continue
            else:
                cart[input_fruit] = cart.get(input_fruit, 0) + input_count
                stock[input_fruit] -= input_count
                break
        else:
            print("Please enter a valid number for the quantity.")                

bill = (
        "Thanks for shopping with us! Here is your bill:\n" + 
        f"{'Product':<10}{'Quantity':<10}{'Price':<10}{'Cost':<10}\n" +
        '\n'.join(f"{item:<10}{quantity:<10}{prices[item]:<10.2f}{quantity * prices[item]:<10.2f}" for item, quantity in cart.items()) +
        f"\n{'Total: ':<10}{sum(cart[item] * prices[item] for item in cart):<10.2f}\n"
        )
missing_items = [item for item in stock if stock[item] == 0]

print(bill)
print(f"{'Missing items: ' + ', '.join(missing_items) if missing_items else 'All items are in stock.'}")