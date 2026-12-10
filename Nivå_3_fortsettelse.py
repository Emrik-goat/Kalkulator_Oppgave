Start_Stopp_Kalkulator = input("Vil du starte kalkulatoren (Ja/Nei)? ")
regne_med_forige = "nei"

historikk = []

if Start_Stopp_Kalkulator.lower() == "ja": # Brukte KI til å finne ut at jeg måtte gjenta "Start_Stopp_Kalkulator ==" etter "or" 
    print("Du har startet kalkulatoren!")
    while Start_Stopp_Kalkulator.lower() == "ja":
        
        if regne_med_forige.lower() == "ja":
            tall_1 = Svar
        else: 
            tall_1 = float(input("Tall 1: "))
        
        regneart = input("Velg regneart(+, -, *, /, ** eller %): ")
        tall_2 = float(input("Tall 2: "))
        if regneart == "+":
            regnestykke_historik = f"{tall_1} + {tall_2} = {tall_1 + tall_2}\n"
            print(f"{tall_1} + {tall_2} = {tall_1 + tall_2}")
            Svar = tall_1 + tall_2
        elif regneart == "-":
            regnestykke_historik = f"{tall_1} - {tall_2} = {tall_1 - tall_2}\n"
            print(f"{tall_1} - {tall_2} = {tall_1 - tall_2}")
            Svar = tall_1 - tall_2
        elif regneart == "*":
            regnestykke_historik = f"{tall_1} * {tall_2} = {tall_1 * tall_2}\n"
            print(f"{tall_1} * {tall_2} = {tall_1 * tall_2}")
            Svar = tall_1 * tall_2
        elif regneart == "/":
            if tall_2 == float(0):
                regnestykke_historik = f"{tall_1} / {tall_2} = 0\n"
                print(f"{tall_1} / {tall_2} = 0")
                Svar = 0
            else:
                regnestykke_historik = f"{tall_1} / {tall_2} = {tall_1 / tall_2}\n"
                print(f"{tall_1} / {tall_2} = {tall_1 / tall_2}")
                Svar = tall_1 / tall_2
        elif regneart == "**":
            regnestykke_historik = f"{tall_1} ** {tall_2} = {tall_1 ** tall_2}\n"
            print(f"{tall_1} ** {tall_2} = {tall_1 ** tall_2}")
            Svar = tall_1 ** tall_2
        elif regneart == "%":
            regnestykke_historik = f"{tall_1} % av {tall_2} = {tall_1 / 100 * tall_2}\n"
            print(f"{tall_1} % av {tall_2} = {tall_1 / 100 * tall_2}")
            Svar = tall_1 / 100 * tall_2
        else:
            print("Ugyldig regneart.")

        historikk.append(regnestykke_historik)
         # Hele denne if-setningen gjør selve utregningen som 2+2=4 ut i fra tallene og regnearten du har gidd
        
        Regne_igjen = input("Vil du regne ut igjen (Ja/Nei/Historie)? ") #!!!
        if Regne_igjen.lower() == "nei":
            print("Du har avsluttet kalkulatoren.")
        elif Regne_igjen.lower() == "ja":
            regne_med_forige = input("Vil du bruke svaret i neste utregning (Ja/Nei)? ")
        elif Regne_igjen.lower() != "ja" and Regne_igjen.lower() != "nei" and Regne_igjen.lower() != "historie": # Brukte KI her til å finne ut at jeg måtte bruke "And" i stedet for "Or"
            print("Ugyldig ord.")
        elif Regne_igjen.lower() == "historie":
            print("\nHistorikk\n")
            for regnestykke in historikk:
                print(regnestykke)
            clear_historie = input("Vil du tilbake eller fjerne historikk (Tilbake/Fjern)? ")
            if clear_historie.lower() == "fjern":
                historikk.clear
                print("\nDu har ingen historikk!\n")
            elif clear_historie.lower() == "tilbake":
                print("Fortsett her!!!")

elif Start_Stopp_Kalkulator.lower() == "nei":
    print("Du har avsluttet kalkulatoren.")
else:
    print("Ugyldig ord.")