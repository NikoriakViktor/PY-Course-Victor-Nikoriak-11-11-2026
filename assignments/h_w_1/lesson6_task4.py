sentence = "London is the capital of Great Britain and LONDON is big"
#dictionary: 'london': 2, 'is': 2, 'the': 1, 'capital': 1,
#'of': 1, 'great': 1, 'britain': 1, 'and': 1, 'big': 1

words = sentence.lower().split()
word_counter = {}
for word in words:
    if word in word_counter:
        word_counter[word] += 1
    else:
        word_counter[word] = 1
print(word_counter)
#AI log: used to check my code and explain errors.