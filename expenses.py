def add_expense(expenses: list[float], value: float):
    """Добавляет расход в список."""
    if value > 0:
        expenses.append(value)
        print(f"Расход {value:.2f} успешно добавлен.")
    else:
        print("Ошибка: сумма расхода должна быть больше нуля.")


def delete_expence(expenses: list[float], index: int):
    """Удаляет расход по индексу."""
    if 0 <= index < len(expenses):
        removed = expenses.pop(index)
        print(f"Расход {removed:.2f} (позиция {index}) удалён.")
    else:
        print("Ошибка: расхода с таким номером не существует.")


def get_total(expenses: list[float]):
    """Возвращает общую сумму расходов."""
    return sum(expenses)


def get_average(expenses: list[float]):
    """Возвращает средний расход."""
    if not expenses:
        return 0.0
    return sum(expenses) / len(expenses)


def print_report(expenses: list[float]):
    """Печатает красивый отчёт по расходам."""
    print("\n" + "=" * 35)
    print("         ОТЧЁТ ПО РАСХОДАМ")
    print("=" * 35)

    if not expenses:
        print("Список расходов пока пуст.")
    else:
        for i, expense in enumerate(expenses, start=1):
            print(f"{i}. {expense:>28.2f} руб.")

        print("-" * 35)
        print(f"Всего операций: {len(expenses):>14}")
        print(f"Общая сумма:    {get_total(expenses):>14.2f} руб.")
        print(f"Средний расход: {get_average(expenses):>14.2f} руб.")

    print("=" * 35 + "\n")


def main():
    expenses: list[float] = []

    while True:
        print("\n--- МЕНЮ ---")
        print("1. Добавить расход")
        print("2. Удалить расход")
        print("3. Показать общую сумму")
        print("4. Показать средний расход")
        print("5. Вывести полный отчёт")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            try:
                value = float(input("Введите сумму расхода: "))
                add_expense(expenses, value)
            except ValueError:
                print("Ошибка: введите корректное число.")

        elif choice == "2":
            if not expenses:
                print("Список расходов пуст, удалять нечего.")
                continue

            print_report(expenses)
            try:
                num = int(input("Введите номер расхода для удаления: "))
                delete_expence(expenses, num)
            except ValueError:
                print("Ошибка: введите целое число.")

        elif choice == "3":
            total = get_total(expenses)
            print(f"\nОбщая сумма расходов: {total:.2f} руб.")

        elif choice == "4":
            avg = get_average(expenses)
            print(f"\nСредний расход: {avg:.2f} руб.")

        elif choice == "5":
            print_report(expenses)

        elif choice == "0":
            print("Выход из программы. До свидания!")
            break

        else:
            print("Неверный пункт меню. Попробуйте снова.")


if __name__ == "__main__":
    main()



# RUB_WORDS = {"руб", "р", "рубль", "рубля", "рублей"}
# COP_WORDS = {"коп", "к", "копейка", "копейки", "копеек"}

# s = input()

# parts = s.lower().split()

# if len(parts) == 2:
#     rub, r = parts

#     if r not in RUB_WORDS:
#         print("Некорректный формат суммы")
#         sys.exit()

#     if not rub.isdecimal():
#         print("Некорректный формат суммы")
#         sys.exit()

#     rub_num = int(rub)
#     cop_num = 0
#     print(f"{rub_num}.{cop_num:02d} ₽")

# elif len(parts) == 4:
#     rub, r, cop, c = parts

#     if r not in RUB_WORDS:
#         print("Некорректный формат суммы")
#         sys.exit()

#     if not rub.isdecimal():
#         print("Некорректный формат суммы")
#         sys.exit()

#     rub_num = int(rub)

#     if c not in COP_WORDS:
#         print("Некорректный формат суммы")
#         sys.exit()

#     if not cop.isdecimal() or int(cop) > 99:
#         print("Некорректный формат суммы")
#         sys.exit()

#     cop_num = int(cop) 

#     print(f"{rub_num}.{cop_num:02d} ₽")
# else:
#     print("Некорректный формат суммы")
#     sys.exit()
