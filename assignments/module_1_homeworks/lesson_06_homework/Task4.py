# AI log: used AI for checking my decision
sentence = "I like to eat apples because they are sweet and juicy and APPLES are my favorite fruit"
list_words = sentence.lower().split()
# the decision with a for loop to create a dictionary
dict_sentence = {}
for word in list_words:    
    dict_sentence[word] = dict_sentence.get(word, 0) + 1
   
# the decision with a dict comprehension to create a dictionary
dict_sentence_comprehension = {}
dict_sentence_comprehension = {word: list_words.count(word) for word in list_words}
# In the dict will be all words from sentence in lowercase as keys and the number of their occurrences in the sentence as values
# Expected:
# {'i': 1, 'like': 1, 'to': 1, 'eat': 1, 'apples': 2, 'because': 1, 'they': 1, 'are': 2, 'sweet': 1, 'and': 2, 'juicy': 1, 'my': 1, 'favorite': 1, 'fruit': 1}
print(f"Dict was created with a for loop: {dict_sentence}")
print(f"Dict was created with a dict comprehension: {dict_sentence_comprehension}")