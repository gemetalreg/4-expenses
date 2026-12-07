expenses = []

while True:
    print("\n--- Меню управления расходами ---")
    print("1. Добавить расход")
    print("2. Показать все расходы")
    print("3. Показать сумму расходов и статистику")
    print("4. Удалить расход")
    print("5. Выход")

    choice = input("Выберите действие (1-5): ").strip()

    if choice == "5":
        print("До свидания!")
        break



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
