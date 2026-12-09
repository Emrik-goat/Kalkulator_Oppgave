Start_Stopp_Kalkulator = input("Vil du starte kalkulatoren (Ja/Nei)? ")

if Start_Stopp_Kalkulator == "Ja" or Start_Stopp_Kalkulator == "ja": # Brukte KI til å finne ut at jeg måtte gjenta "Start_Stopp_Kalkulator ==" etter "or" 
    print("Du har startet kalkulatoren!")
    while Start_Stopp_Kalkulator == "Ja" or Start_Stopp_Kalkulator == "ja":
        tall_1 = float(input("Tall 1: "))
        regneart = input("Velg regneart(+, -, *, /, ** eller %): ")
        tall_2 = float(input("Tall 2: "))
        if regneart == "+":
            print(str(tall_1), "+", str(tall_2), "=", tall_1 + tall_2)
        elif regneart == "-":
            print(str(tall_1), "-", str(tall_2), "=", tall_1 - tall_2)
        elif regneart == "*":
            print(str(tall_1), "*", str(tall_2), "=", tall_1 * tall_2)
        elif regneart == "/":
            if tall_2 == float(0):
                print(str(tall_1), "/", str(tall_2), "=", 0)
            else:
                print(str(tall_1), "/", str(tall_2), "=", tall_1 / tall_2)
        elif regneart == "**":
            print(str(tall_1), "**", str(tall_2), "=", tall_1 ** tall_2)
        elif regneart == "%":
            print(str(tall_1), "%", "av", str(tall_2), "=", tall_1 / 100 * tall_2)
        else:
        # Hele denne if-setningen gjør selve utregningen som 2+2=4 ut i fra tallene og regnearten du har gidd
            print("Ugyldig regneart.")
        Start_Stopp_Kalkulator = input("Vil du regne ut igjen (Ja/Nei)? ")
        if Start_Stopp_Kalkulator == "Nei" or Start_Stopp_Kalkulator == "nei":
            print("Du har avsluttet kalkulatoren.")
        elif Start_Stopp_Kalkulator != "Ja" and Start_Stopp_Kalkulator != "Nei" and Start_Stopp_Kalkulator != "ja" and Start_Stopp_Kalkulator != "nei": # Brukte KI her til å finne ut at jeg måtte bruke "And" i stedet for "Or"
            print("Ugyldig ord.")

elif Start_Stopp_Kalkulator == "Nei" or Start_Stopp_Kalkulator == "nei":
    print("Du har avsluttet kalkulatoren.")
else:
    print("Ugyldig ord.")



