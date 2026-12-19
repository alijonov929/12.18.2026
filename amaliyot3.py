# amal = input("amal kiriting:+, -, *, /:")
# kalkulator_1= float(input("son kiriting:"))
# kalkulator_2= float(input("son kiriting:"))
# if amal == "+":
#     natija = kalkulator_1 + kalkulator_2
#     print(f"{kalkulator_1} + {kalkulator_2} = {natija}")
# elif amal == "-":
#     natija = kalkulator_1 - kalkulator_2
#     print(f"{kalkulator_1} - {kalkulator_2} = {natija}")
# elif amal == "*":
#     natija = kalkulator_1 * kalkulator_2
#     print(f"{kalkulator_1} * {kalkulator_2} = {natija}")
# elif amal == "/":
#     natija = kalkulator_1 / kalkulator_2
#     print(f"{kalkulator_1} / {kalkulator_2} = {natija}")
# else:
#     print("Noto'g'ri amal kiritildi!")


import random
oylangan_son = random.randint(1, 10)
print("1 dan 10 gacha bo'lgan oylagan sonni toping.")
urinishlar = 3

for urinish in range(urinishlar):
    taxmin = int(input("Sizning taxminingiz: "))
    
    if taxmin < oylangan_son:
        print("Sizning taxminingiz kichikroq. Qayta urinib ko'ring.")
    elif taxmin > oylangan_son:
        print("Sizning taxminingiz kattaroq. Qayta urinib ko'ring.")
    else:
        print(f"Tabriklaymiz! Siz {urinish + 1}-urinishda to'g'ri topdingiz.")
        break
else:
    print(f"Yaxshi harakat! Siz {urinishlar} urinishda ham to'g'ri topa olmadingiz. Oylangan son: {oylangan_son}")