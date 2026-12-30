# AI log: used for checking the code for errors and improvements

def make_operation(operation, *args):

    if not args:
        return "The list of numbers is empty."
    
    match operation:
        case "+":
            total = sum(args)
        case "-":
            total = args[0]
            for num in args[1:]:
                total -= num                
        case "*":
            total = args[0]
            for num in args[1:]:
                total *= num
        case "/":                
            total = args[0]
            if 0 in args[1:]:
                return "Error: Division by zero is not allowed."
            for num in args[1:]:
                total /= num
        case _:
            return "Unknown operation. Please use '+', '-', '*', or '/'."

    return total
    
print(make_operation('-', 10) ) # result -> 10
print(make_operation('*', 2, 0.5, 3)) # result -> 3.0
# print(make_operation('/', 3, 2, 0))
# print(make_operation('**', 3, 2, 0))