from week8.opdracht5class import Klant


def maak_klanten():
    klanten = [
        Klant(1, "Bram", "061118292"),
        Klant(2, "Jan", "069123292"),
        Klant(3, "Paul", "069234983298"),
        Klant(4, "Anna", "068929293"),
        Klant(5, "Henk", "0698298189219"),
    ]
    return klanten


def main():
    klanten_lijst = maak_klanten()

    for klant in klanten_lijst:
        print(klant)

if __name__ == "__main__":
    main()