Start_Stopp_Kalkulator = input("Vil du starte kalkulatoren (Ja/Nei)? ")
regne_med_forige = "nei"

if Start_Stopp_Kalkulator == "Ja" or Start_Stopp_Kalkulator == "ja": # Brukte KI til å finne ut at jeg måtte gjenta "Start_Stopp_Kalkulator ==" etter "or" 
    print("Du har startet kalkulatoren!")
    while Start_Stopp_Kalkulator == "Ja" or Start_Stopp_Kalkulator == "ja":
        
        if regne_med_forige == "Ja" or regne_med_forige == "ja":
                    if regne_med_forige == "Ja" or regne_med_forige == "ja":
                        tall_1 = Svar
                        regneart = input("Velg regneart(+, -, *, /, ** eller %): ")
                        tall_2 = float(input("Tall 2: "))                        
                        if regneart == "+":
                            print(str(tall_1), "+", str(tall_2), "=", tall_1 + tall_2)
                            Svar = tall_1 + tall_2
                        elif regneart == "-":
                            print(str(tall_1), "-", str(tall_2), "=", tall_1 - tall_2)
                            Svar = tall_1 - tall_2
                        elif regneart == "*":
                            print(str(tall_1), "*", str(tall_2), "=", tall_1 * tall_2)
                            Svar = tall_1 * tall_2
                        elif regneart == "/":
                            if tall_2 == float(0):
                                print(str(tall_1), "/", str(tall_2), "=", 0)
                                Svar = 0
                            else:
                                print(str(tall_1), "/", str(tall_2), "=", tall_1 / tall_2)
                                Svar = tall_1 / tall_2
                        elif regneart == "**":
                            print(str(tall_1), "**", str(tall_2), "=", tall_1 ** tall_2)
                            Svar = tall_1 ** tall_2
                        elif regneart == "%":
                            print(str(tall_1), "%", "av", str(tall_2), "=", tall_1 / 100 * tall_2)
                            Svar = tall_1 / 100 * tall_2
                        else:
                            print("Ugyldig regneart.")
        else:   
            tall_1 = float(input("Tall 1: "))
            regneart = input("Velg regneart(+, -, *, /, ** eller %): ")
            tall_2 = float(input("Tall 2: "))
            if regneart == "+":
                print(str(tall_1), "+", str(tall_2), "=", tall_1 + tall_2)
                Svar = tall_1 + tall_2
            elif regneart == "-":
                print(str(tall_1), "-", str(tall_2), "=", tall_1 - tall_2)
                Svar = tall_1 - tall_2
            elif regneart == "*":
                print(str(tall_1), "*", str(tall_2), "=", tall_1 * tall_2)
                Svar = tall_1 * tall_2
            elif regneart == "/":
                if tall_2 == float(0):
                    print(str(tall_1), "/", str(tall_2), "=", 0)
                    Svar = 0
                else:
                    print(str(tall_1), "/", str(tall_2), "=", tall_1 / tall_2)
                    Svar = tall_1 / tall_2
            elif regneart == "**":
                print(str(tall_1), "**", str(tall_2), "=", tall_1 ** tall_2)
                Svar = tall_1 ** tall_2
            elif regneart == "%":
                print(str(tall_1), "%", "av", str(tall_2), "=", tall_1 / 100 * tall_2)
                Svar = tall_1 / 100 * tall_2
            else:
                print("Ugyldig regneart.")
         # Hele denne if-setningen gjør selve utregningen som 2+2=4 ut i fra tallene og regnearten du har gidd
        Regne_igjen = input("Vil du regne ut igjen (Ja/Nei)? ") #!!!
        if Regne_igjen == "Nei" or Regne_igjen == "nei":
            print("Du har avsluttet kalkulatoren.")
        if Regne_igjen == "Ja" or Regne_igjen == "ja":
            regne_med_forige = input("Vil du bruke svaret i neste utregning (Ja/Nei)? ")
        elif Start_Stopp_Kalkulator != "Ja" and Start_Stopp_Kalkulator != "Nei" and Start_Stopp_Kalkulator != "ja" and Start_Stopp_Kalkulator != "nei": # Brukte KI her til å finne ut at jeg måtte bruke "And" i stedet for "Or"
            print("Ugyldig ord.")

elif Start_Stopp_Kalkulator == "Nei" or Start_Stopp_Kalkulator == "nei":
    print("Du har avsluttet kalkulatoren.")
else:
    print("Ugyldig ord.")