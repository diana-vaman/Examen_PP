class Strategy:
    def trateazaEroare(self, mesaj:str):
        pass
class ErrorStrategy(Strategy):
    def trateazaEroare(self,mesaj:str):
        try:
            f=open("error.txt","a")
            f.write(mesaj)
        except FileNotFoundError:
            print("Fisierul nu exista")
class WarningStrategy(Strategy):
    def trateazaEroare(self,mesaj:str):
        try:
            f=open("warning.txt","a")
            f.write(mesaj)
        except FileNotFoundError:
            print("Fisierul nu exista")
class CriticalStrategy(Strategy):
    def trateazaEroare(self,mesaj:str):
        try:
            f=open("critical.txt","a")
            f.write(mesaj)
        except FileNotFoundError:
            print("Fisierul nu exista")
class Context:
    def __init__(self):
        self.strategy=Strategy()
    def setStrategy(self,strategie:Strategy):
        self.strategy=strategie
    def execute(self,mesaj):
        self.strategy.trateazaEroare(mesaj)
class stabilireContext:
    def __init__(self):
        self.context=Context()
    def error_type(self,mesaj:str):
        if(mesaj.startswith("2")):
            self.context.setStrategy(WarningStrategy())
        else:
            if(mesaj.startswith("1")):
                self.context.setStrategy(ErrorStrategy())
            else:
                if(mesaj.startswith("0")):
                    self.context.setStrategy(CriticalStrategy())
                else:
                    print("Mesaj de eroare invalid")
    def procesareErori(self,mesaj:str):
        self.error_type(mesaj)
        self.context.execute(mesaj)
def main():
    mesajWarning="2-se scrie in fisierul de warning"
    mesajEroare="1-se scrie in fisierul de erori"
    mesajCritic="0-se scrie in fisierul critic"

    CE=stabilireContext()
    CE.procesareErori(mesajEroare)
    CE.procesareErori(mesajCritic)
    CE.procesareErori(mesajWarning)
if __name__=="__main__":
    main()