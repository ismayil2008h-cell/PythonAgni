# Практическая работа № 3
# Лекция 4. «Встроенные структуры данных»

# Задание 1.
# Найти строку в списке и вывести индекс найденного элемента.

words = ["яблоко", "груша", "банан", "апельсин"]

print("Список строк:", words)
search_word = input("Введите строку для поиска: ")

if search_word in words:
    print("Индекс найденного элемента:", words.index(search_word))
else:
    print("Такой строки нет в списке")


# Задание 2.
# Удалить дубликаты элементов из списка.

numbers = list(map(int, input("Введите числа через пробел: ").split()))
unique_numbers = []

for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print("Список без дубликатов:", unique_numbers)


# Задание 3.
# Найти количество повторений элементов в списке с помощью словаря.

numbers = list(map(int, input("Введите числа через пробел: ").split()))
counts = {}

for number in numbers:
    if number in counts:
        counts[number] += 1
    else:
        counts[number] = 1

print("Количество повторений элементов:")
print(counts)


# Задание 4.
# Найти и удалить минимальное целое число, не меняя порядок элементов.

numbers = list(map(int, input("Введите целые числа через пробел: ").split()))

if len(numbers) == 0:
    print("Список пуст")
else:
    minimum = min(numbers)
    numbers.remove(minimum)
    print("Минимальное число:", minimum)
    print("Список после удаления:", numbers)
