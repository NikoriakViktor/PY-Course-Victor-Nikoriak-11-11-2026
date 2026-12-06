def favorite_movie(movie_name):
    return f"Мій улюблений фільм називається {movie_name}"

new_string = "2001: Космічна одіссея"

print(favorite_movie(new_string))
# Виклик favorite_movie("Дюна") без print() не виведе нічого на екран:
# "Дюна" підставиться в movie_name, return поверне рядок "Мій улюблений фільм називається Дюна",
# але ми не передаємо цей результат у print() і не зберігаємо його.
favorite_movie("Дюна") #

def favorite_movie_2(movie_name):
    print(f"Мій улюблений фільм називається {movie_name}")

# Виклик print(favorite_movie_2(new_string)) виведе два рядки:
# Мій улюблений фільм називається 2001: Космічна одіссея
# None
# Спочатку спрацює print() всередині самої функції favorite_movie_2. Оскільки
# у цій функції немає оператора return, за замовчуванням вона нічого не повертає, тобто None,
# яке потім і виводить по дефолту print(favorite_movie_2(new_string)) разом із 'Мій улюблений фільм називається 2001: Космічна одіссея.'

print(favorite_movie_2(new_string))