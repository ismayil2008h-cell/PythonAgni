# Практическая работа 4.
# Лекция 5 «Функции и модульность»


# Задание 1.
# Переписать задания 2 и 4 из Практической работы 2 с помощью функций.

# Задание 2 из Практической работы 2.
def calculate(operation, value_1, value_2):
    if operation == '+':
        return value_1 + value_2
    elif operation == '-':
        return value_1 - value_2
    elif operation == '*':
        return value_1 * value_2
    elif operation == '/':
        if value_2 == 0:
            return "На ноль делить нельзя"
        return value_1 / value_2
    else:
        return "Неизвестная операция"


operation = input("Введите операцию (+, -, *, /): ")
value_1 = int(input("Введите первое число: "))
value_2 = int(input("Введите второе число: "))
print("Результат:", calculate(operation, value_1, value_2))


# Задание 4 из Практической работы 2.
def info(month):
    if month < 1 or month > 12:
        return "Некорректный номер месяца"

    quarter = (month - 1) // 3 + 1

    if month in (12, 1, 2):
        season = "Зима"
    elif month in (3, 4, 5):
        season = "Весна"
    elif month in (6, 7, 8):
        season = "Лето"
    else:
        season = "Осень"

    return "Квартал: " + str(quarter) + ", сезон: " + season


month = int(input("Введите номер месяца: "))
print(info(month))


# Задание 2.
# Подсчитать количество символов, которые записаны в словаре.
def count_symbols(sentence, symbols):
    for symbol in symbols:
        symbols[symbol] = sentence.count(symbol)

    for symbol in symbols:
        print(symbol, "-", symbols[symbol])


sentence = input("Введите предложение: ")

symbols = {
    'а': 0,
    'о': 0,
    'и': 0,
    'е': 0
}

count_symbols(sentence.lower(), symbols)


# Задание 3.
# Посчитать количество символов от m до z.
def count_letters(text):
    count = 0

    for letter in text:
        if 'm' <= letter <= 'z':
            count += 1

    return count


text = input("Введите строку из английских букв от a до z: ")
print("Количество символов от m до z:", count_letters(text))
