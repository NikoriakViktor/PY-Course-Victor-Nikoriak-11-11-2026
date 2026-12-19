# AI log: asked if str has a builtin method for letter detection

input_str = input('Enter a string to check: ')

chars_count = 0
letters_count = 0
digits_count = 0
punctuations_count = 0

idx = 0

while idx < len(input_str):
    current_char = input_str[idx]
    chars_count += 1    

    if current_char.isdigit():
        digits_count += 1
    elif current_char.isalpha():
        letters_count += 1
    elif not current_char.isspace():
        punctuations_count += 1

    idx += 1

print("Chars:", chars_count, "Digits:", digits_count, "Punctuations:", punctuations_count)