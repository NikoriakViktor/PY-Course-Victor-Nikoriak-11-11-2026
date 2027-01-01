def make_country(name, capital):
    return {"name": name, "capital": capital}
country_1 = make_country("Burundi", "Gitega")
print(country_1)

country_2 = make_country (capital = "Paris", name = "Burundi")
print(country_2)

#   {'name': 'Kyiv', 'capital': 'Ukraine'}
print(make_country("Kyiv", "Ukraine"))
#AI log: used for checking and explaining