# Практическая работа 6.
# Лекция 7 «Основы ООП»

# Создаем класс студента.
class Student:
    def __init__(self, name, group, tel_number):
        self.name = name
        self.group = group
        self.grades = []
        self.__tel_number = tel_number  # Приватный атрибут


    # Добавление оценки студенту.
    def add_grade(self, grade):
        if 1 <= grade <= 5:
            self.grades.append(grade)
        else:
            print("Оценка должна быть от 1 до 5")


    # Получение среднего балла.
    def get_average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)


    # Вывод информации о студенте.
    def info(self):
        print("Имя:", self.name)
        print("Группа:", self.group)
        print("Оценки:", self.grades)
        print("Средний балл:", round(self.get_average(), 2))
        print("Телефон:", self.__tel_number)
        print()


# Создаем трех студентов.
student1 = Student("Исмаил Халджанов", "36-64", "+7 900 111-22-33")
student2 = Student("Анна Иванова", "36-64", "+7 900 222-33-44")
student3 = Student("Максим Петров", "36-64", "+7 900 333-44-55")

# Добавляем оценки с помощью метода add_grade().
student1.add_grade(5)
student1.add_grade(4)
student1.add_grade(5)

student2.add_grade(4)
student2.add_grade(3)
student2.add_grade(5)

student3.add_grade(3)
student3.add_grade(4)
student3.add_grade(4)

# Выводим информацию о каждом студенте.
print("=== Студент 1 ===")
student1.info()

print("=== Студент 2 ===")
student2.info()

print("=== Студент 3 ===")
student3.info()
