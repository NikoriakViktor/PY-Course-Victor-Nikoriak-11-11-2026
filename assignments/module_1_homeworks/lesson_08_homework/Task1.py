# AI log: none

def favorite_movie(name):
    return f"My favorite movie is named {name}"

new_string = "Breaking Bad"
print(favorite_movie(new_string))

favorite_movie("The Unforgivable") # This line will not print anything because the function is called but its return value is not printed or stored.

def favorite_movie_2(name):
    print(f"My favorite movie is named {name}")

print(favorite_movie_2(new_string)) # This line will print the output of the function because the function itself contains a print statement.