def vraag_getal():
    while True:
        try:
            getal = int(input("Geef een getal tussen 1 en 10: "))
        except ValueError:
            print("Ongeldig getal. Voer een geheel getal in.")
            continue

        if 1 <= getal <= 10:
            return getal

        print("Het getal moet tussen 1 en 10 liggen.")


gekozen_getal = vraag_getal()
print(f"Getal: {gekozen_getal}")
