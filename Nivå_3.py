print("Kalkulator nivå tre.\n")
Start_Stopp_Kalkulator = input("Vil du starte kalkulatoren (Ja/Nei)? ")
regne_med_forige = "nei"
Regne_1 = False
Regne_2 = False
historikk = ["Du har ingen historikk!"]


if Start_Stopp_Kalkulator.lower() == "ja": 
    if Regne_1 == False:
        print("\nDu har startet kalkulatoren!\n")
    Regne_1 = True
    while Start_Stopp_Kalkulator.lower() == "ja":
    
        meny = input("Hva vil du gjøre (Regne ut/Historikk/Avslutt)? \n")
        if meny.lower() != "regne ut" and meny.lower() != "historikk" and meny.lower() != "avslutt": # .lower() gjør at det du skirver som input blir til småe bokstaver.
            print("\nUgyldig kommando.\n")
            continue
        if Regne_2 == True and meny.lower() == "regne ut":
            regne_med_forige = input("\nVil du bruke svaret i neste utregning (Ja/Nei)? \n")
            if regne_med_forige.lower() != "ja" and regne_med_forige.lower() != "nei": # Brukte KI til å vite at jeg måtte bruke "and" i stedet for "or".
                print("\nIkke ja eller nei!")
                continue
            
        while meny.lower() == "regne ut":
            
            if regne_med_forige.lower() == "ja":
                tall_1 = Svar
            else: 
                tall_1 = float(input("\nTall 1: "))
            
            regneart = input("\nVelg regneart(+, -, *, /, ** eller %): ")
            tall_2 = float(input("\nTall 2: "))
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
                continue
            
            Regne_2 = True
            if "Du har ingen historikk!" in historikk:
                historikk.append(regnestykke_historik)
                historikk.remove("Du har ingen historikk!")
            else:
                historikk.append(regnestykke_historik)
                
            break
            # Hele denne while-loopen gjør selve utregningen som 2+2=4 ut i fra tallene og regnearten du har gitt.
        while meny.lower() == "historikk":
            print("\nHistorikk:\n")
            for regnestykke in historikk:
                print(regnestykke) # Brukte KI til å gi meg en bedre måte å vise historikken på i stedet for "print(historikk)."
            clear_historie = input("Vil du tilbake eller fjerne historikk (Tilbake/Fjern)? \n")
            if clear_historie.lower() == "tilbake":
                break
            elif clear_historie.lower() == "fjern":
                historikk.clear()
                historikk.insert(0, "Du har ingen historikk!")
                continue
            else:
                print("\nUgyldig kommando.")
                continue
        if meny.lower() == "avslutt":
            Start_Stopp_Kalkulator = "nei"
        # Denne while-loopen ordner alt med historikken som å vise den of fjerne den
elif Start_Stopp_Kalkulator.lower() == "nei":
    print("Du har avsluttet kalkulatoren.")
else:
    print("Ugyldig ord. tar det som et nei :(")