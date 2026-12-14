# Напишіть prices.pyдві функції: with_discount(price, percent)повертаючу ціну мінус відсоток, округлену
# до двох знаків після коми, та total(prices)повертаючу суму списку цін, округлену до двох знаків після коми.)
# Внизу prices.pyдодайте if __name__ == "__main__":блок, який викликає обидві функції один раз і виводить результати.
# При report.pyімпорті обох функцій з pricesзастосуйте знижку 15% до [1200, 899, 450]та виведіть список знижок та їх загальну суму.
# Запустіть обидва файли: python prices.py, потім python report.py. Напишіть у коментарі, що кожен з них надрукував і чому вони
# надрукували різні речі.

def with_discount(price: float, percent: float) -> float:
    """Повертає ціну зі знижкою (у відсотках), округлену до 2 знаків."""
    discounted = price - (price * (percent / 100))
    return round(discounted, 2)


def total(prices: list[float]) -> float:
    """Повертає суму списку цін, округлену до 2 знаків."""
    return round(sum(prices), 2)


if __name__ == "__main__":
    sale_price = with_discount(1000, 15)
    sum_total = total([1000, 500, 250])
    print("Приклад ціни зі знижкою:", sale_price)
    print("Приклад загальної суми:", sum_total)

