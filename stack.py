"""
Модуль реализации стека на основе связного списка.

Предоставляет классы для работы со стеком (LIFO) для хранения
типов топлива в бочках.
"""


class StackNode:
    """
    Узел связного списка для реализации стека.

    Атрибуты:
        fuel_type (int): Тип топлива в бочке.
        next (StackNode|None): Ссылка на следующий узел стека.
    """

    def __init__(self, fuel_type):
        """
        Инициализация узла стека.

        Параметры:
            fuel_type (int): Тип топлива для хранения в узле.
        """
        self.fuel_type = fuel_type
        self.next = None


class Stack:
    """
    Класс стека на основе связного списка.

    Реализует структуру данных LIFO для управления бочками
    с топливом в отсеках баржи.

    Атрибуты:
        top_node (StackNode|None): Ссылка на верхний элемент стека.
    """

    def __init__(self):
        """Инициализация пустого стека."""
        self.top_node = None

    def is_empty(self):
        """
        Проверка стека на наличие элементов.

        Возвращает:
            bool: True, если стек пуст; False в противном случае.
        """
        return self.top_node is None

    def push(self, fuel_type):
        """
        Добавление элемента на вершину стека.

        Параметры:
            fuel_type (int): Тип топлива для добавления в стек.
        """
        new_node = StackNode(fuel_type)
        new_node.next = self.top_node
        self.top_node = new_node

    def pop(self):
        """
        Удаление элемента с вершины стека.

        Исключения:
            RuntimeError: Если попытка удаления из пустого стека.
        """
        if self.is_empty():
            raise RuntimeError("Попытка извлечения из пустого стека")
        self.top_node = self.top_node.next

    def top(self):
        """
        Получение значения верхнего элемента стека без удаления.

        Возвращает:
            int: Тип топлива верхнего элемента стека.

        Исключения:
            RuntimeError: Если попытка доступа к пустому стеку.
        """
        if self.is_empty():
            raise RuntimeError("Попытка доступа к вершине пустого стека")
        return self.top_node.fuel_type