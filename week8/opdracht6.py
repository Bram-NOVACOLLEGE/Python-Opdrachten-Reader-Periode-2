from week8.opdracht6class import Contact


def main():
    adresboek = [
        Contact("Bram", "0611182920"),
        Contact("Anna", "0689292931"),
        Contact("Jan", "0691232924"),
        Contact("Paul", "0692349832"),
        Contact("Henk", "0698298189"),
        Contact("Sanne", "0645129873"),
    ]

    while True:
        print("\n1. Toevoegen | 2. Bekijken | 3. Stoppen")
        keuze = input("Keuze:")

        if keuze == "1":
            naam = input("Naam:")
            telefoon = input("Telefoon:")
            adresboek.append(Contact(naam, telefoon))
        elif keuze == "2":
            for contact in adresboek:
                print(contact)
        elif keuze == "3":
            break


if __name__ == "__main__":
    main()