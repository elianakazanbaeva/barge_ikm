"""
Модуль моделирования баржи с отсеками для хранения бочек с топливом.

Предоставляет класс Barge для управления операциями погрузки и разгрузки
бочек с контролем ограничений.
"""

from stack import Stack


def validate_operation(barge, compartment_num):
    """
    Проверка корректности номера отсека.

    Параметры:
        barge (Barge): Объект баржи.
        compartment_num (int): Номер отсека для проверки.

    Возвращает:
        bool: True, если номер отсека в диапазоне [1, num_compartments].
    """
    return 1 <= compartment_num <= barge.num_compartments


class Barge:
    """
    Класс для моделирования баржи с отсеками для бочек топлива.

    Моделирует работу баржи с поддержкой операций погрузки и разгрузки
    бочек по принципу стека (LIFO). Контролирует максимальное количество
    бочек и отслеживает ошибки.

    Атрибуты:
        num_compartments (int): Количество отсеков на барже.
        max_barrels (int): Максимальное допустимое количество бочек.
        current_barrels (int): Текущее количество бочек на барже.
        max_barrels_ever (int): Максимальное количество бочек за всё время.
        compartments (list[Stack|None]): Список стеков для отсеков.
        error_occurred (bool): Флаг возникновения ошибки.
        error_message (str): Конкретное сообщение об ошибке.
    """

    def __init__(self, compartments_count, max_capacity):
        """
        Инициализация баржи с заданными параметрами.

        Параметры:
            compartments_count (int): Количество отсеков (K), от 1 до 100000.
            max_capacity (int): Максимальное количество бочек (P), от 1 до 100000.
        """
        self.num_compartments = compartments_count
        self.max_barrels = max_capacity
        self.current_barrels = 0
        self.max_barrels_ever = 0
        self.compartments = [None] * (compartments_count + 1)
        self.error_occurred = False
        self.error_message = ""

        for i in range(1, compartments_count + 1):
            self.compartments[i] = Stack()

    def load(self, compartment_num, fuel_type):
        """
        Погрузка бочки с топливом в указанный отсек.

        Параметры:
            compartment_num (int): Номер отсека для погрузки (1-based).
            fuel_type (int): Тип топлива в бочке.

        Примечание:
            Устанавливает error_occurred и error_message при ошибке.
        """
        if self.error_occurred:
            return

        if not validate_operation(self, compartment_num):
            self.error_occurred = True
            self.error_message = f"Ошибка: отсек {compartment_num} не существует (допустимые номера: 1-{self.num_compartments})"
            return

        self.current_barrels += 1

        if self.current_barrels > self.max_barrels:
            self.error_occurred = True
            self.error_message = f"Ошибка: превышен лимит бочек (максимум: {self.max_barrels}, попытка загрузить: {self.current_barrels})"
            return

        try:
            self.compartments[compartment_num].push(fuel_type)

            if self.current_barrels > self.max_barrels_ever:
                self.max_barrels_ever = self.current_barrels
        except Exception:
            self.error_occurred = True
            self.error_message = "Ошибка: не удалось погрузить бочку в отсек"

    def unload(self, compartment_num, expected_fuel_type):
        """
        Разгрузка бочки с топливом из указанного отсека.

        Параметры:
            compartment_num (int): Номер отсека для разгрузки (1-based).
            expected_fuel_type (int): Ожидаемый тип топлива.

        Примечание:
            Устанавливает error_occurred и error_message при ошибке.
        """
        if self.error_occurred:
            return

        if not validate_operation(self, compartment_num):
            self.error_occurred = True
            self.error_message = f"Ошибка: отсек {compartment_num} не существует (допустимые номера: 1-{self.num_compartments})"
            return

        try:
            if self.compartments[compartment_num].is_empty():
                self.error_occurred = True
                self.error_message = f"Ошибка: попытка разгрузки из пустого отсека {compartment_num}"
                return

            actual_fuel_type = self.compartments[compartment_num].top()
            if actual_fuel_type != expected_fuel_type:
                self.error_occurred = True
                self.error_message = f"Ошибка: несоответствие типа топлива в отсеке {compartment_num} (ожидалось: {expected_fuel_type}, фактически: {actual_fuel_type})"
                return

            self.compartments[compartment_num].pop()
            self.current_barrels -= 1
        except Exception:
            self.error_occurred = True
            self.error_message = "Ошибка: не удалось разгрузить бочку из отсека"

    def has_error(self):
        """
        Проверка наличия ошибок в работе баржи.

        Возвращает:
            bool: True, если была ошибка или баржа не пуста.
        """
        if self.error_occurred:
            return True
        if self.current_barrels != 0:
            self.error_message = f"Ошибка: баржа не пуста после всех операций (осталось бочек: {self.current_barrels})"
            return True
        return False

    def get_max_barrels(self):
        """
        Получение максимального количества бочек за всё время работы.

        Возвращает:
            int: Пиковое значение количества бочек на барже.
        """
        return self.max_barrels_ever

    def get_error_message(self):
        """
        Получение конкретного сообщения об ошибке.

        Возвращает:
            str: Текст ошибки или пустая строка, если ошибок нет.
        """
        return self.error_message