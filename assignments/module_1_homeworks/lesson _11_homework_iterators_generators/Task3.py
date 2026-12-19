# AI log: used for checking the code for errors and improvements

def even_squares(numbers):
    for n in numbers:
        if n % 2 == 0:
            # Bug: return stops the function and returns only the first even square.
            # Using yield makes the function a generator that produces all even squares.
            yield n * n 
evens = even_squares(range(10))
# print may prints [0, 4, 16, 36, 64]
print(list(evens)) # original code returns TypeError

squares = (n * n for n in range(5))
# prints 16
print(max(squares)) # original code do not executed
# Bug: max() exhausts the generator, so we need to create a new one before calling sum()
squares = (n * n for n in range(5)) 
# print may prints 30 but prints 0 
print(sum(squares)) # original code do not executed