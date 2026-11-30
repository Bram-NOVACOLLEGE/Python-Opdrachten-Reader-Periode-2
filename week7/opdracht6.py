try:
    getal = int(input("Voer een getal in om 100 door te delen: "))
    resultaat = 100 / getal
    print(f"Het resultaat is: {resultaat}")

except ValueError:
    print("Foutmelding: Voer een geldig geheel getal in, geen tekst of kommagetallen.")

except ZeroDivisionError:
    print("Foutmelding: Delen door nul is niet toegestaan.")
