from functools import wraps
def interactiune_om_pisica(func):
    @wraps(func)
    def wrapper(self,animal):
        func(self,animal)
        if isinstance(animal.biologie,Pisica):
            print(f" -> {self.biologie.nume} mangaie pisica {animal.biologie.nume} si ii da mancare.")
    return wrapper

def interactiune_pisica_caine(func):
    @wraps(func)
    def wrapper(self,animal):
        func(self,animal)
        if isinstance(animal.biologie,Caine):
            print(f" -> {self.biologie.nume} se zbarleste si fuge in copac de frica lui {animal.biologie.nume}!")
    return wrapper

def interactiune_om_femeie(func):
    @wraps(func)
    def wrapper(self, persoana):
        func(self, persoana)
        if isinstance(self.biologie, Om) and isinstance(persoana.biologie, Femeie):
            print(f" -> {self.biologie.nume} o saluta politicos pe doamna {persoana.biologie.nume}.")
    return wrapper

class Mamifer:
    def __init__(self,nume):
        self.nume=nume
    def spune_ce_e(self):
        pass

class Om(Mamifer):
    def spune_ce_e(self):
        print(f"Sunt om si ma cheama: {self.nume}")

class Femeie(Om):
    def spune_ce_e(self):
        print(f"Sunt femeie si ma cheama: {self.nume}")

class Caine(Mamifer):
    def spune_ce_e(self):
        print(f"Sunt caine si ma cheama: {self.nume}")

class Pisica(Mamifer):
    def spune_ce_e(self):
        print(f"Sunt pisica si ma cheama: {self.nume}")

class Entitate:
    def __init__(self,biologie:Mamifer):
        self.biologie=biologie
    def prezinta_te(self):
        self.biologie.spune_ce_e()
    def interactioneaza(self,alt_animal):
        print(f"\n[{self.biologie.nume} initiaza contactul cu {alt_animal.biologie.nume}]")

class EntitateActiva(Entitate):
    @interactiune_om_pisica
    @interactiune_pisica_caine
    @interactiune_om_femeie
    def interactioneaza(self, alt_animal):
        super().interactioneaza(alt_animal)
def main():
    # Cream implementările biologice
    bio_om = Om("Alex")
    bio_femeie = Femeie("Ana")
    bio_pisica = Pisica("Luna")
    bio_caine = Caine("Rex")

    # Trecem implementările prin POD (Bridge)
    om = EntitateActiva(bio_om)
    femeie = EntitateActiva(bio_femeie)
    pisica = EntitateActiva(bio_pisica)
    caine = EntitateActiva(bio_caine)

    # Prezentari
    om.prezinta_te()
    caine.prezinta_te()

    # Interactiuni (aici se declanseaza decoratorii automat)
    om.interactioneaza(pisica)   # Apeleaza decoratorul om-pisica
    pisica.interactioneaza(caine) # Apeleaza decoratorul pisica-caine
    om.interactioneaza(femeie)   # Apeleaza decoratorul om-femeie

if __name__ == '__main__':
    main()