while True:
  invoer = input("Voer een geldig getal in: ")
  try:
    getal = float(invoer)
    break
  except ValueError:
    print("Dat is geen geldig getal. Probeer het opnieuw.")

print(f"Je hebt het getal {getal} ingevoerd.")
