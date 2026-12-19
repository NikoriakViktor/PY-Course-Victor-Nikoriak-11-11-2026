# AI log: used for checking the code for errors and improvements 

import functools

def stop_words(words: list):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            sentence = func(*args, **kwargs)
            for word in words:
                sentence = sentence.replace(word, "*")
            return sentence
        return wrapper
    return decorator

@stop_words(['pepsi', 'BMW'])
def create_slogan(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"

assert create_slogan("Steve") == "Steve drinks * in his brand new *!"
# create_slogan("BMW") returns "* drinks * in his brand new *!"
print(create_slogan("BMW"))
# create_slogan("Pepsi") returns "Pepsi drinks * in his brand new *!"
print(create_slogan("Pepsi"))