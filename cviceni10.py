class Auto:
    def __init__(self, spz, znacka, spotreba, kapacita):
        self.spz = spz
        self.znacka = znacka
        self.spotreba = spotreba
        self.kapacita = kapacita
        self.palivo = 0
        self.najeto = 0

    def natankuj(self, litry):
        if litry > self.kapacita - self.palivo:
            raise ValueError("nelze natankovat")
        self.palivo += litry

    def dojezd(self):
        return self.palivo / self.spotreba * 100

    def jed(self, km):
        if km > self.dojezd():
            raise ValueError("nelze ujet")
        self.najeto += km
        self.palivo -= km / 100 * self.spotreba

    def __str__(self):
        return f"Auto {self.znacka} s SPZ {self.spz}: {self.spotreba} km/100, {self.palivo}/{self.kapacita} l, {self.najeto} km"


class garaz:
    def __init__(self, nazev, auta):
        self.nazev = nazev
        self.auta = []


    def pridej_auto(self, auto):
        self.auto.append(auto)

    def najdi_auto(self, spz):
        for auto in self.auta:
            if self.auto.spz == spz:
            return auto
        else:
            return None

    def celkem_najeto(self):
        najezd = 0
        for auto in self.auta:
            najezd += auto.najeto
        return najezd

    def potrebuji_natankovat(self):
        seznam = []
        for auto in self.auta:
            if auto.palivo == 0:
                seznam.append(auto)
        return seznam

    

    


if __name__ == "__main__":
    auto = Auto("1A2B3C4", "Skoda", 8.5, 90)
    print(auto)
    auto.natankuj(90)
    print(auto)
    auto.jed(1000)
    print(auto)
