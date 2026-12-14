# AI log: used AI for checking the code
# The first call returns a function, while the second call calls that function.
def get_greeter():
    def greet(name):
        return f"Hello, my name is {name}!"
    return greet

print(get_greeter()) # prints a function object because get_greeter returns the inner function
print(get_greeter()("Vasyl")) #  prints "Hello, my name is Vasyl!" because the returned function is called with the argument "Vasyl"