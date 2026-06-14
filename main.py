"""
Основной модуль программы моделирования работы баржи.

Точка входа в программу. Реализует циклическое меню с возможностью:
- ручного ввода данных,
- загрузки данных из файла,
- мгновенного вывода результата и конкретной ошибки,
- выхода в любой момент по команде 'q'/'exit'.

Не использует сторонние библиотеки.
"""

from barge import Barge
from functions import (
    print_menu,
    print_instructions,
    print_help,
    parse_operation,
    read_data_from_file,
    ask_yes_no,
    show_result_and_errors,
)


def is_exit_command(user_input):
    """
    Проверка, является ли ввод командой выхода.

    Параметры:
        user_input (str): Введённая пользователем строка.

    Возвращает:
        bool: True, если это команда выхода ('q', 'exit', 'quit').
    """
    return user_input.strip().lower() in ['q', 'exit', 'quit']


def run_manual_input():
    """
    Режим ручного ввода данных.

    Возвращает:
        tuple: (barge, max_capacity) при успехе, либо (None, None) при выходе.
    """
    print("\n--- Режим ручного ввода ---")
    print("(введите 'q' в любом поле для выхода)\n")

    raw = input("> Введите количество операций (N): ")
    if is_exit_command(raw):
        return None, None

    while True:
        try:
            num_operations = int(raw)
            if num_operations < 1 or num_operations > 100000:
                print(f"Ошибка: значение должно быть от 1 до 100000!")
                raw = input("> Введите количество операций (N): ")
                if is_exit_command(raw):
                    return None, None
                continue
            break
        except ValueError:
            print("Ошибка: введите целое число!")
            raw = input("> Введите количество операций (N): ")
            if is_exit_command(raw):
                return None, None

    raw = input("> Введите количество отсеков (K): ")
    if is_exit_command(raw):
        return None, None
    while True:
        try:
            num_compartments = int(raw)
            if num_compartments < 1 or num_compartments > 100000:
                print(f"Ошибка: значение должно быть от 1 до 100000!")
                raw = input("> Введите количество отсеков (K): ")
                if is_exit_command(raw):
                    return None, None
                continue
            break
        except ValueError:
            print("Ошибка: введите целое число!")
            raw = input("> Введите количество отсеков (K): ")
            if is_exit_command(raw):
                return None, None

    raw = input("> Введите максимальное количество бочек (P): ")
    if is_exit_command(raw):
        return None, None
    while True:
        try:
            max_capacity = int(raw)
            if max_capacity < 1 or max_capacity > 100000:
                print(f"Ошибка: значение должно быть от 1 до 100000!")
                raw = input("> Введите максимальное количество бочек (P): ")
                if is_exit_command(raw):
                    return None, None
                continue
            break
        except ValueError:
            print("Ошибка: введите целое число!")
            raw = input("> Введите максимальное количество бочек (P): ")
            if is_exit_command(raw):
                return None, None

    barge = Barge(num_compartments, max_capacity)

    print(f"\n> Введите {num_operations} операций в формате:")
    print("  [Операция] [Номер отсека] [Тип топлива]")
    print("  Пример: + 1 5   (погрузить бочку типа 5 в отсек 1)")
    print("  (введите 'q' для выхода)\n")

    i = 0
    while i < num_operations:
        raw = input(f"Операция {i + 1}/{num_operations}: ")
        if is_exit_command(raw):
            print("Ввод прерван пользователем.")
            return None, None

        try:
            op, compartment_num, fuel_type = parse_operation(raw, num_compartments)
        except ValueError as e:
            print(f"  Ошибка: {e}")
            print("  Повторите ввод этой операции.")
            continue

        if op == '+':
            barge.load(compartment_num, fuel_type)
            print(f"  -> Погружена бочка: отсек {compartment_num}, тип {fuel_type}")
        else:
            barge.unload(compartment_num, fuel_type)
            print(f"  -> Разгружена бочка: отсек {compartment_num}, тип {fuel_type}")

        i += 1

    return barge, max_capacity


def run_file_input():
    """
    Режим загрузки данных из файла.

    Возвращает:
        tuple: (barge, max_capacity) при успехе, либо (None, None) при ошибке.
    """
    print("\n--- Загрузка данных из файла ---")
    print("(введите 'q' для выхода)\n")

    filename = input("> Введите путь к файлу: ").strip()
    if is_exit_command(filename):
        return None, None

    try:
        num_operations, num_compartments, max_capacity, operations = read_data_from_file(filename)
    except (FileNotFoundError, ValueError, IOError) as e:
        print(f"\nОшибка чтения файла: {e}")
        return None, None

    print(f"\nЗагружено: N={num_operations}, K={num_compartments}, P={max_capacity}")
    print(f"Количество операций: {len(operations)}\n")

    barge = Barge(num_compartments, max_capacity)

    for i, (op, compartment_num, fuel_type) in enumerate(operations, start=1):
        if op == '+':
            barge.load(compartment_num, fuel_type)
            print(f"Операция {i}/{num_operations}: + {compartment_num} {fuel_type}")
            print(f"  -> Погружена бочка: отсек {compartment_num}, тип {fuel_type}")
        else:
            barge.unload(compartment_num, fuel_type)
            print(f"Операция {i}/{num_operations}: - {compartment_num} {fuel_type}")
            print(f"  -> Разгружена бочка: отсек {compartment_num}, тип {fuel_type}")

    return barge, max_capacity


def main():
    """
    Основная функция программы.

    Реализует циклическое меню:
        1. Ручной ввод данных (результат выводится сразу)
        2. Загрузка из файла (результат выводится сразу)
        3. Сброс данных
        4. Справка
        5. Выход

    Выход возможен в любой момент командой 'q'/'exit'/'quit'.
    """
    print_instructions()

    barge = None
    max_capacity = None

    while True:
        print_menu()

        choice = input("\n> Ваш выбор: ").strip()

        if is_exit_command(choice):
            print("\nВыход из программы...")
            break

        if choice == '5':
            print("\nВы уверены, что хотите выйти? (да/нет)")
            confirm = input("> ").strip().lower()
            if confirm in ['да', 'д', 'yes', 'y']:
                print("\n╔══════════════════════════════════════════════════════════╗")
                print("║         Спасибо за использование программы!              ║")
                print("║              До новых встреч!                            ║")
                print("╚══════════════════════════════════════════════════════════╝")
                break
            else:
                print("Выход отменён.")
                continue

        elif choice == '1':
            barge, max_capacity = run_manual_input()

            if barge is None:
                print("\nВвод отменён. Возврат в меню.")
            else:
                show_result_and_errors(barge, max_capacity)
                if ask_yes_no("\nХотите завершить программу? (да/нет): "):
                    print("\nДо свидания!")
                    break

        elif choice == '2':
            barge, max_capacity = run_file_input()

            if barge is None:
                print("\nЗагрузка отменена или произошла ошибка. Возврат в меню.")
            else:
                show_result_and_errors(barge, max_capacity)
                if ask_yes_no("\nХотите завершить программу? (да/нет): "):
                    print("\nДо свидания!")
                    break

        elif choice == '3':
            if ask_yes_no("\nСбросить все данные? (да/нет): "):
                barge = None
                max_capacity = None
                print("Данные сброшены.")
            else:
                print("Сброс отменён.")

        elif choice == '4':
            print_help()

        else:
            print("\nОшибка: неверный пункт меню. Выберите от 1 до 5.")


if __name__ == "__main__":
    """Точка входа: запускает main() при непосредственном выполнении скрипта."""
    main()