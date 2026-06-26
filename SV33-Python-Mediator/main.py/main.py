from abc import ABC,abstractmethod
class Mediator(ABC):
    @abstractmethod
    def trimite_mesaj(self,mesaj,furnica):
        pass
#implementare mediator
class chatMusuroi(Mediator):
    def __init__(self):
        self.furnici=[]
    def add_furnica(self,furnica):
        self.furnici.append(furnica)
    def trimite_mesaj(self,mesaj,furnica):
        for f in self.furnici:
            if f!=furnica:
                f.print_msj(mesaj,furnica)
class Furnica:
    def __init__(self,nume,mediator):
        self.nume=nume
        self.mediator=mediator
        self.mediator.add_furnica(self)
    def spune(self,mesaj):
        self.mediator.trimite_mesaj(mesaj,self)
    def print_msj(self,mesaj,expediator):
        print(f"[{expediator.nume} zice]:{mesaj}")
    def numele(self):
        return self.nume
def main():
    chat=chatMusuroi()

    furnicaMica=Furnica("Furnica Mica", chat)
    furni=Furnica("Furni", chat)
    furnicuta=Furnica("Furnicuta", chat)

    furnicaMica.spune("Drum bun")
    furni.spune("Pericol")
    furnicuta.spune("Vreau mancare")
if __name__=="__main__":
    main()