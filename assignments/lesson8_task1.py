def favorite_movie(name):
    return f"My favorite movie is named {name}"
new_string = "Home Alone"

# will print the string
print(favorite_movie(new_string))

# will return the string, not print it
favorite_movie("Dune")

def favorite_movie_2(name):
    print(f"My favorite movie is named {name}")
print(favorite_movie_2(new_string))
#AI log: used for checking and explaining