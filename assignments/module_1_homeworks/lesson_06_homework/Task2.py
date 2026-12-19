# AI log: used AI for checking my decision

list_tuples = [(i, i ** 2) for i in range(1, 11)]
print(list_tuples)

# a version with a regular for loop is easier for me because I see how the list is build
# however version with list compmrehention is shorter and more elegant
list_tuples = []
for i in range(1, 11):
    list_tuples.append((i, i ** 2))
print(list_tuples)