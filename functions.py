"""
Модуль вспомогательных функций для ввода-вывода, валидации и работы с файлами.

Предоставляет функции для безопасного ввода данных, чтения из файла,
валидации операций и вывода инструкций.
Не использует сторонние библиотеки.
"""


def safe_input_int(prompt, min_val, max_val):
    """
    Безопасный ввод целого числа с проверкой диапазона.

    Параметры:
        prompt (str): Текст приглашения для ввода.
        min_val (int): Минимальное допустимое значение.
        max_val (int): Максимальное допустимое значение.

    Возвращает:
        int: Корректное целое число в диапазоне [min_val, max_val].
    """
    while True:
        try:
            value = int(input(prompt))
            if value < min_val or value > max_val:
                print(f"Ошибка: значение должно быть от {min_val} до {max_val}!")
                continue
            return value
        except ValueError:
            print("Ошибка: введите целое число!")


def parse_operation(line, max_compartments):
    """
    Парсинг одной строки операции.

    Параметры:
        line (str): Строка в формате "+ A B" или "- A B".
        max_compartments (int): Максимально допустимый номер отсека.

    Возвращает:
        tuple: (op, compartment_num, fuel_type) при успехе.

    Исключения:
        ValueError: При некорректном формате строки.
    """
    parts = line.strip().split()

    if len(parts) != 3:
        raise ValueError(f"Неверный формат строки: '{line}' (ожидается 3 значения)")

    op, comp_str, fuel_str = parts

    if op not in ['+', '-']:
        raise ValueError(f"Неверная операция '{op}' (допустимы '+' или '-')")

    try:
        compartment_num = int(comp_str)
        fuel_type = int(fuel_str)
    except ValueError:
        raise ValueError(f"Номер отсека и тип топлива должны быть числами в строке: '{line}'")

    if compartment_num < 1 or compartment_num > max_compartments:
        raise ValueError(f"Номер отсека {compartment_num} вне диапазона [1, {max_compartments}]")

    return op, compartment_num, fuel_type


def read_data_from_file(filename):
    """
    Чтение данных баржи из файла.

    Формат файла:
        Первая строка: N K P (через пробел)
        Следующие N строк: операции в формате "+ A B" или "- A B"

    Параметры:
        filename (str): Путь к файлу с данными.

    Возвращает:
        tuple: (num_operations, num_compartments, max_capacity, operations),
            где operations — список кортежей (op, compartment_num, fuel_type).

    Исключения:
        FileNotFoundError: Если файл не найден.
        ValueError: При некорректном формате данных в файле.
        IOError: При ошибке чтения файла.
    """
    try:
        f = open(filename, 'r', encoding='utf-8')
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл '{filename}' не найден")
    except IOError:
        raise IOError(f"Ошибка открытия файла '{filename}'")

    try:
        lines = []
        for line in f:
            stripped = line.strip()
            if stripped:
                lines.append(stripped)
    finally:
        f.close()

    if len(lines) < 1:
        raise ValueError("Файл пуст")

    header = lines[0].split()
    if len(header) != 3:
        raise ValueError(f"Первая строка должна содержать 3 числа (N K P), получено: '{lines[0]}'")

    try:
        num_operations = int(header[0])
        num_compartments = int(header[1])
        max_capacity = int(header[2])
    except ValueError:
        raise ValueError(f"Первая строка должна содержать целые числа: '{lines[0]}'")

    if num_operations < 1 or num_compartments < 1 or max_capacity < 1:
        raise ValueError("N, K, P должны быть >= 1")

    operations = []
    for i, line in enumerate(lines[1:num_operations + 1], start=1):
        try:
            op, comp, fuel = parse_operation(line, num_compartments)
            operations.append((op, comp, fuel))
        except ValueError as e:
            raise ValueError(f"Ошибка в строке {i + 1}: {e}")

    if len(operations) != num_operations:
        raise ValueError(
            f"Ожидалось {num_operations} операций, получено {len(operations)}"
        )

    return num_operations, num_compartments, max_capacity, operations


def print_menu():
    """Вывод главного меню программы."""
    print("\n╔══════════════════════════════════════════════════════════╗")
    print("║                  ГЛАВНОЕ МЕНЮ                            ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print("║  1. Ввести данные вручную                                ║")
    print("║  2. Загрузить данные из файла                            ║")
    print("║  3. Сбросить данные и начать заново                      ║")
    print("║  4. Показать справку                                     ")
    print("║  5. Выход из программы                                   ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print("  (В любой момент введите 'q' или 'exit' для выхода)")


def print_instructions():
    """Вывод инструкций по работе с программой."""
    print("\n╔══════════════════════════════════════════════════════════╗")
    print("║              МОДЕЛИРОВАНИЕ РАБОТЫ БАРЖИ                  ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print("║ Программа моделирует работу баржи с отсеками, где каждая ║")
    print("║ операция - это погрузка или разгрузка бочек с топливом.  ║")
    print("║ Отсеки работают по принципу стека (LIFO):                ║")
    print("║  - Можно разгружать только последнюю добавленную бочку   ║")
    print("║                                                          ║")
    print("║ Требования:                                              ║")
    print("║  1. Количество отсеков: 1-100000                         ║")
    print("║  2. Максимальное количество бочек: 1-100000              ║")
    print("║  3. Тип топлива - целое число                            ")
    print("╚══════════════════════════════════════════════════════════╝")


def print_help():
    """Вывод справки по формату ввода данных."""
    print("\n╔══════════════════════════════════════════════════════════╗")
    print("║                      СПРАВКА                             ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print("║ Формат файла:                                            ║")
    print("║   Строка 1: N K P  (числа через пробел)                  ║")
    print("║   Строки 2..N+1: операции                                ║")
    print("║     + A B  — погрузить бочку типа B в отсек A            ║")
    print("║     - A B  — разгрузить бочку типа B из отсека A         ║")
    print("║                                                          ║")
    print("║ Пример файла:                                            ║")
    print("║   6 1 2                                                  ║")
    print("║   + 1 1                                                  ║")
    print("║   + 1 2                                                  ║")
    print("║   - 1 2                                                  ")
    print("║   - 1 1                                                  ║")
    print("║   + 1 3                                                  ║")
    print("║   - 1 3                                                  ║")
    print("╚══════════════════════════════════════════════════════════╝")


def ask_yes_no(prompt):
    """
    Запрос ответа 'да'/'нет' у пользователя.

    Параметры:
        prompt (str): Текст вопроса.

    Возвращает:
        bool: True, если пользователь ответил 'да'; False в противном случае.
    """
    while True:
        answer = input(prompt).strip().lower()
        if answer in ['да', 'д', 'yes', 'y']:
            return True
        if answer in ['нет', 'н', 'no', 'n']:
            return False
        print("Пожалуйста, введите 'да' или 'нет'.")


def show_result_and_errors(barge, max_capacity):
    """
    Вывод результата работы баржи и конкретной ошибки (если есть).

    Параметры:
        barge (Barge): Объект баржи.
        max_capacity (int): Максимальное количество бочек.
    """
    print("\n" + "═" * 54)

    if barge.has_error():
        print("  РЕЗУЛЬТАТ: Error")
        print("═" * 54)
        print(f"\n  {barge.get_error_message()}")
    else:
        print(f"  РЕЗУЛЬТАТ: {barge.get_max_barrels()}")
        print("═" * 54)
        print(f"\n  Максимальное количество бочек на барже: {barge.get_max_barrels()}")
        print("  Статус: успешное завершение, ошибок нет")

    print("═" * 54)