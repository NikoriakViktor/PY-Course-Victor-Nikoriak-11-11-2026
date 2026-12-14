from prices import total, with_discount

# ПРОГНОЗ ДО ЗАПУСКУ:
# Блок `if __name__ == "__main__":` у файлі `prices.py` НЕ запуститься під час імпорту `report.py`,
# оскільки при імпорті значення `__name__` всередині `prices.py` дорівнює `"prices".

raw_prices = [1200, 899, 450]
percent = 15
result_prices = []

for current_price in raw_prices:
    price_percent = with_discount(current_price, percent)
    result_prices.append(price_percent)

sum_total = total(result_prices)

print("Ціни зі знижкою (15%):", result_prices)
print("Загальна сума зі знижкою:", sum_total)


# 1. `python prices.py`:
#    Приклад ціни зі знижкою: 850.0
#    Приклад загальної суми: 1750
#
# 2. `python report.py`:
#    Ціни зі знижкою (15%): [1020.0, 764.15, 382.5]
#    Загальна сума зі знижкою: 2166.65
#
# 4. Одне речення про побачене після запуску `report.py`:
#    Під час виконання `python report.py` вивелися лише результати самого `report.py`, а тестові рядки з `if __name__ == "__main__":` у `prices.py` не з'явилися, бо модуль було імпортовано, а не запущено напряму.