tall_1 = int(input("Tall 1: "))
regneart = input("Velg regneart(+, -, *, / eller **): ")
tall_2 = int(input("Tall 2: "))

if regneart == "+":
    print(str(tall_1), "+", str(tall_2), "=", tall_1 + tall_2)
elif regneart == "-":
    print(str(tall_1), "-", str(tall_2), "=", tall_1 - tall_2)
elif regneart == "*":
    print(str(tall_1), "*", str(tall_2), "=", tall_1 * tall_2)
elif regneart == "/":
    print(str(tall_1), "/", str(tall_2), "=", tall_1 / tall_2)
elif regneart == "**":
    print(str(tall_1), "**", str(tall_2), "=", tall_1 ** tall_2)
else:
    print("ugyldig input.")