# AI Log: Asked how to write modulus and floor division

# Task. Using python as a calculator. Make a program with 2 numbers saved in separate variables a and b, then print the result for each of the following: addition, subtraction, division, multiplication, exponent (power), modulus, floor division. Label every line with an f-string, and use f"{value:.2f}" wherever the result is a float — otherwise division will print fifteen decimal places.

a = 1
b = 6
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} / {b} = {a / b:.2f}")
print(f"{a} * {b} = {a * b}")
print(f"{a} ** {b} = {a**b}")
print(f"{a} % {b} = {a % b}")
print(f"{a} // {b} = {a // b}")
