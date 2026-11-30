from week8.opdracht3class1 import Klant
from week8.opdracht3class2 import Persoon


persoon1 = Persoon("Bram", 17)
print(persoon1.naam)
print(persoon1.leeftijd)


def maak_klanten():
    klanten = [
        Klant(1, "Bram", "061118292"),
        Klant(2, "Jan", "069123292"),
        Klant(3, "Paul", "069234983298"),
        Klant(4, "Anna", "068929293"),
        Klant(5, "Henk", "0698298189219"),
    ]
    return klanten


klanten_lijst = maak_klanten()

for klant in klanten_lijst:
    print(klant)
