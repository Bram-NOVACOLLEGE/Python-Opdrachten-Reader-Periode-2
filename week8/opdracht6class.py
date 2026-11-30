class Contact:
    def __init__(self, naam, telefoon):
        self.naam = naam
        self.telefoon = telefoon

    def __str__(self):
        return f"{self.naam}: {self.telefoon}"
