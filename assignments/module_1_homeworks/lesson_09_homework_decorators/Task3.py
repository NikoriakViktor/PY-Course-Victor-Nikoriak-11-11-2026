# AI log: used for checking the code for errors and improvements 
# AI suggests doing this

# def _add(a, b):
#     return a + b

# def _sub(a, b):
#     return a - b

# def _div(a, b):
#     return a / b

# def _mul(a, b):
#     return a * b

# def _pow(a, b):
#     return a ** b

# def operation_mapper(operation):
#     match operation:
#         case "+":
#             return _add
#         case "-":
#             return _sub
#         case "/":
#             return _div
#         case "*":
#             return _mul
#         case "**":
#             return _pow

# this is my decision
def operation_mapper(operation):
    def _add(a, b):
        match operation:
            case "+":
                return a + b
            case "-":
                return a - b
            case "/":
                return a / b
            case "*":
                return a * b
            case "**":
                return a ** b
    return _add

print(operation_mapper("+")(1, 2))  # prints 3
# operation_mapper("/")(7, 2) returns 3.5
print(operation_mapper("/")(7, 2)) 
# operation_mapper("**")(2, 10) returns 1024
print(operation_mapper("**")(2, 10))
# operation_mapper is not a decorator because it does not take a function as an argument