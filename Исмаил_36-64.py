# Задание 1.
def function(employed, vacation):
    return employed and not vacation
employed = bool(input("Работаешь?: "))
vacation = bool(input("В отпуске?: "))
print(function(employed, vacation))

# Задание 2.

def calculate(operation, value_1, value_2):
    if operation == '+':
        return value_1 + value_2
    elif operation == '-':
        return value_1 - value_2
    elif operation == '*':
        return value_1 * value_2
    elif operation == '/':
        return value_1 / value_2
    else:
        return "Неизвестная операция"

operation_s = str(input("Оператор: "))
v_1 = int(input("Число 1: "))
v_2 = int(input("Число 2: "))
print(calculate(operation_s, v_1, v_2))

# Задание 3.
def sum_b(a, b):
    total = 0
    for number in range(a, b + 1):
        total += number
    return total

num_1 = int(input("число 1: "))
num_2 = int(input("число 2: "))

print(sum_b(num_1, num_2))

# Задание 4.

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

    return f"Месяц: {month} квартал: {quarter} сезон: {season}"

num_month = int(input("номер месяца: "))
print(info(num_month))

# Задание 5.

grades = []
while True:
    value = int(input("Введите оценку (или -1 для завершения): "))
    if value == -1:
        break
    grades.append(value)

if len(grades) == 0:
    print("Оценок не было введено")
average = sum(grades) / len(grades)

if average >= 90:
    letter = 'A'
elif average >= 80:
    letter = 'B'
elif average >= 70:
    letter = 'C'
elif average >= 60:
    letter = 'D'
else:
    letter = 'F'

print("Средний балл: ", average, "\n", "Оценка: ", letter)
