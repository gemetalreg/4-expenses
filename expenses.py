import sys


s = input("Rub and cop: ")

rub, r, cop, c = s.split()

if r != "руб":
    print("Некорректный формат суммы")
    sys.exit()

if not rub.isnumeric():
    print("Некорректный формат суммы")
    sys.exit()

rub_num = int(rub)

if not c:
    print(f"{rub_num:.2f}")

if c != "коп":
    print("Некорректный формат суммы")
    sys.exit()

if not cop.isnumeric():
    print("Некорректный формат суммы")
    sys.exit()

cop_num = int(cop) 

_sum = rub_num + (cop_num / 100)

print(f"{_sum:.2f}")
