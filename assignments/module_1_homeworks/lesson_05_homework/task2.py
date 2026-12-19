# AI log: none
# There is first three obtained numbers: 7, 14, 21
# The number 35 is'nt needed number because it is multiple of 5

i = 1
end_num = 100
num_list = []
multiple_7_list = []

while i <= end_num:    
    num_list += [i]    
    if i % 7 == 0 and not i % 5 == 0:
        multiple_7_list  += [i]
    i += 1

print(f"num_list: {num_list}")  
print(f"multiple_7_list: {multiple_7_list}")
