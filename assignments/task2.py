

days = ["Понеділок", "Вівторок", "Середа", "Четвер", "П'ятниця", "Субота", "Неділя"]
week = dict(enumerate(days, start=1))
reverse_week = dict(zip(days, range(1, len(days) + 1)))

print("день:", days[5]) # очікуємо: Понеділок
print("тиждень:", week[1]) # очікуємо: Понеділок
print('зворотній рахунок:', reverse_week["Субота"]) # очікуємо: 6

# Порівняння результатів:
print("Чи збігаються days[0] та week[1]:", days[0] == week[1])
print("Чи відповідає reverse_week[week[1]] ключу 1:", reverse_week[week[1]] == 1)

# Завдання 4.
# Лічильник слів
# Створіть та роздрукуйте словник, у якому всі унікальні слова sentenceє клавішами нижнього регістру,
# а їхні частоти – значеннями.
# sentence = "Some random sentence"
# # write your program here
# Використайте .split(). Виберіть власне речення з 8–12 слів без розділових знаків, у якому принаймні
# одне слово повторюється в іншому відмінку. Перед запуском напишіть очікуваний словник у коментарі.

sentence = "Маленький пес бачить великого пса і біжить за псом"

words = sentence.lower().split()
print(words)
word_counts = {}
for word in words:
    word_counts[word] = word_counts.get(word, 0) + 1
# Очікуваний результат - всі слова будуть зі значенням - 1.
print(word_counts)