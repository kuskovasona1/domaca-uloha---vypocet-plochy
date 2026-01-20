import math

class Tvar:
    def vypočitaj_plochu(self):
        pass

class obdlznik(Tvar):
    def __init__(self, dlzka, sirka):
        self.dlzka = dlzka
        self.sirka = sirka

    def vypocitaj_plochu(self):
        return self.dlzka * self.sirka

class pravouhly_trojuholnik(Tvar):
    def __init__(self, dlzka, sirka):
        self.dlzka = dlzka
        self.sirka = sirka

    def vypocitaj_plochu(self):
        return (self.dlzka * self.sirka) / 2

class kruh(Tvar):
    def __init__(self, polomer):
        self.polomer = polomer

    def vypocitaj_plochu(self):
        return math.pi * (self.polomer **2)

tvary = [
    obdlznik(5, 3),
    pravouhly_trojuholnik(3, 5),
    kruh(4)
]

for tvar in tvary:
    print(tvar.vypocitaj_plochu())