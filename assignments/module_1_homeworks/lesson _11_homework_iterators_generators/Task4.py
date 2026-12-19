# AI log: used for checking the code for errors and improvements

# A list is better when we need to access elements by index
# or iterate over the same values multiple times.
import sys

def evens_list(num: int):
    return [i for i in range(num) if i % 2 == 0]

def evens_gen(num: int):
    i = 0
    while i < num:
        if i % 2 == 0:
            yield i
        i += 1        

even_list = evens_list(300_000)
even_gen = evens_gen(300_000)

counter = 0
for i in even_gen:
    print(i)
    counter += 1
    if counter == 10:
        break

print(sys.getsizeof(even_list)) # 1283160
print(sys.getsizeof(even_gen)) # 192