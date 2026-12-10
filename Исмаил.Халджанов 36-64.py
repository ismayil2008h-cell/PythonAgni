# Практическая работа 7.
# Лекция 8 «Базовая магия ООП»

from abc import ABC, abstractmethod
import math


# Задание 1.
# Создать базовый класс Shape с абстрактным методом area и выводом наименования фигуры.
class Shape(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def print_parameters(self):
        pass

    def __str__(self):
        return self.name

    # Сравнение площадей фигур.
    def __eq__(self, other):
        if not isinstance(other, Shape):
            return NotImplemented
        return self.area() == other.area()


# Класс Circle.
class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Круг")
        self.radius = radius



    def area(self):
        return math.pi * self.radius ** 2

    def print_parameters(self):
        print(f"Фигура: {self.name}, радиус: {self.radius}")


# Класс Rectangle.
class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Прямоугольник")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def print_parameters(self):
        print(f"Фигура: {self.name}, ширина: {self.width}, высота: {self.height}")


# Ввод данных для фигур.
radius = float(input("Введите радиус круга: "))
width = float(input("Введите ширину прямоугольника: "))
height = float(input("Введите высоту прямоугольника: "))

circle = Circle(radius)
rectangle = Rectangle(width, height)

# Вывод параметров и площадей.
print("\nПараметры фигур:")
circle.print_parameters()
rectangle.print_parameters()

print("\nПлощади фигур:")
print(f"Площадь круга: {circle.area():.2f}")
print(f"Площадь прямоугольника: {rectangle.area():.2f}")

# Сравнение площадей (больше, меньше или равны).
print("\nСравнение площадей:")
if circle.area() > rectangle.area():
    print("Площадь круга больше площади прямоугольника")
elif circle.area() < rectangle.area():
    print("Площадь круга меньше площади прямоугольника")
else:
    print("Площади фигур равны")

# Проверка метода __eq__.
print("Площади равны (через __eq__):", circle == rectangle)
