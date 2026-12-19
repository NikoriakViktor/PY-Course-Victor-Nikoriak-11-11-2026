# AI log: used for checking the code for errors and improvements

def with_index(iterable, start=0):
    for item in iterable:
        yield start, item
        start += 1

# The outputs differ because the first call creates a generator object,
# while list() consumes the generator and collects its yielded values.
print(with_index("abc", 1)) # prints a generator object with its memory address
print(list(with_index("abc", 1))) # prints [(1, 'a'), (2, 'b'), (3, 'c')]