import sys


s = input("Rub and cop: ")

parts = s.lower().split()

if len(parts) == 2:
    rub, r = parts

    if r != "руб":
        print("Некорректный формат суммы")
        sys.exit()

    if not rub.isnumeric():
        print("Некорректный формат суммы")
        sys.exit()

    rub_num = int(rub)
    print(f"{rub_num:.2f}")

elif len(parts) == 4:
    rub, r, cop, c = parts

    if r != "руб":
        print("Некорректный формат суммы")
        sys.exit()

    if not rub.isnumeric():
        print("Некорректный формат суммы")
        sys.exit()

    rub_num = int(rub)

    if c != "коп":
        print("Некорректный формат суммы")
        sys.exit()

    if not cop.isnumeric():
        print("Некорректный формат суммы")
        sys.exit()

    cop_num = int(cop) 

    _sum = rub_num + (cop_num / 100)

    print(f"{_sum:.2f} ₽")
else:
    print("Некорректный формат суммы")
    sys.exit()