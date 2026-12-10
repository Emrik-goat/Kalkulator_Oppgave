Start_stopp_kalkulator = input("Vil du starte kalkulatoren? ")
if Start_stopp_kalkulator == "ja" or Start_stopp_kalkulator == "Ja":
    while Start_stopp_kalkulator == "Ja" or Start_stopp_kalkulator == "ja":
        regnestykke = input("Skriv et regnestykke: ")
        print(regnestykke, "=", eval(regnestykke))
        Start_stopp_kalkulator = input("Vil du regne igjen? ")
        if Start_stopp_kalkulator == "nei" or Start_stopp_kalkulator == "Nei":
            print("Du avslutter kalkulatoren")

else: 
    print("Kalkulatoren starter ikke.")