class Klant:
    def __init__(self, klant_id, naam, telefoonnummer):
        self.klant_id = klant_id
        self.naam = naam
        self.telefoonnummer = telefoonnummer

    def __str__(self):
        return f"Klant {self.klant_id}: {self.naam} (Telefoonnummer: {self.telefoonnummer})"
