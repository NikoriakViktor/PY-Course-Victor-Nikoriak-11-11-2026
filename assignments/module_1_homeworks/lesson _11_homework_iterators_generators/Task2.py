# AI log: used for checking the code for errors and improvements

def in_range(start, end, step=1):
    i = start
    if step > 0:
        while i < end:
            yield i
            i += step
    else:
        while i > end:
            yield i
            i += step

# list(in_range(10, 0, -3)) returns [10, 7, 4, 1]
# list(in_range(5, 1)) returns []

assert list(in_range(10, 0, -3)) == [i for i in range(10, 0, -3)]
assert list(in_range(5, 1)) == [i for i in range(5, 1)]