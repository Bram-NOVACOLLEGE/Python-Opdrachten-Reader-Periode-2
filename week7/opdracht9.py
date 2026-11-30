try:
    getal = int(input("Geef een getal:"))
except ValueError:
    print("Ongeldig getal")
else:
    print(getal)
