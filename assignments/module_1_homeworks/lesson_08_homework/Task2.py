# AI log: none

def make_country(name, capital):
    return {
        "name": name,
        "capital": capital
    }

print(make_country("Ukraine", "Kyiv"))
print(make_country(capital = "Kyiv", name = "Ukraine"))
# Call 'make_country("Kyiv", "Ukraine")' will return {'name': 'Kyiv', 'capital': 'Ukraine'}
print(make_country("Kyiv", "Ukraine"))