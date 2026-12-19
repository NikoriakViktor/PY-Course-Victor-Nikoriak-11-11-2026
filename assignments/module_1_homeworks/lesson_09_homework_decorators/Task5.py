# AI log: used for checking the code for errors and improvements # If the decorator checks length before type,
# create_slogan(12345) will raise:
# TypeError: object of type 'int' has no len()
# because len() cannot be applied to integers.
# Therefore the type must be checked before the length.
# If the decorator checks length before type,
# create_slogan(12345) will raise:
# TypeError: object of type 'int' has no len()
# because len() cannot be applied to integers.
# Therefore the type must be checked before the length.

import functools

def arg_rules(type_: type, max_length: int, contains: list):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            check_type_list = [isinstance(arg, type_) for arg in args] # validate the type of all positional arguments.
            if False in check_type_list:                
                print(f"Argument of function '{func.__name__}' must be of type {type_.__name__}!")
                return False
            check_len_list = [(len(arg) <= max_length) for arg in args] # validate the length of all positional arguments.
            if False in check_len_list:                
                print(f"Argument exceeds maximum length ({max_length})")
                return False
            for symbol in contains:
                for string in args:
                    if symbol not in string:
                        print(f"Argument of function '{func.__name__}' must contain all required elements: {contains}")
                        return False
            return func(*args, **kwargs)
        return wrapper
    return decorator

@arg_rules(type_=str, max_length=15, contains=['05', '@'])
def create_slogan(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"

assert create_slogan('johndoe05@gmail.com') is False
assert create_slogan('S@SH05') == 'S@SH05 drinks pepsi in his brand new BMW!'

@arg_rules(type_=str, max_length=5, contains=['i'])
def make_country(name, capital):
    return {
        "name": name,
        "capital": capital
    }

print(make_country("Ukraine", "Kyiv"))