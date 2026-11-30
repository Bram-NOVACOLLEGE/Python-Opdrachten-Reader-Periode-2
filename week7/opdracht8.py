try:
    getal = int(input("Geef een getal: "))
except ValueError:
    print("Ongeldig getal")
print(getal)

# Hij geeft een foutmelding bij hell0 invoeren, want hello is geen getal dus mislukt de try.