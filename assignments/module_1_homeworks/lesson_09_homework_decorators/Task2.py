# AI log: used for checking the code for errors and improvements 

import functools

def logger(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        args_str = ', '.join(str(arg) for arg in args) if args else ''
        kwargs_str = ', '.join(f"{key}={val!r}" for key, val in kwargs.items()) if kwargs else ''
        comma_sep = ', ' if args and kwargs else '' 
        print(
            f"{func.__name__} called with "
            f"{args_str}{comma_sep}{kwargs_str}"
            )
        return func(*args, **kwargs)
    return wrapper

@logger
def add(x, y):
    return x + y

@logger
def square_all(*args):
    return [arg ** 2 for arg in args]

@logger
def test_some2(a, b, c):
    return a

# first line prints 'add called with 4,5'
# second line prints 9 
print(add(4, 5)) 
# With functools.wraps: add.__name__ -> 'add'
# Without functools.wraps: add.__name__ -> 'wrapper'
print(add.__name__)
print(square_all(2, 3, 4))
print(test_some2(1, b = 2, c = 3))
print(test_some2(a = 1, b = 2, c = 3))