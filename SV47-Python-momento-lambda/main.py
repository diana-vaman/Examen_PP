class Momento:
    def __init__(self,lista):
        self.lista=lista
    def getState(self):
        return self.lista
class Originator:
    def __init__(self,lista):
        self.lista=lista
    def f1(self):
        functie=lambda x:x+1 if x%2==0 else x
        self.lista=[functie(x) for x in self.lista]
    def f2(self):
        functie=lambda x:3*x*x-2*x+1
        self.lista=[functie(x) for x in self.lista]
    def f3(self):
        functie=lambda x,y:x+y
        self.lista=[functie(x,y) for x, y in self.lista]
    def save(self)->Momento:
        return Momento(self.lista)
    def restore(self,momento:Momento):
        self.lista=momento.getState()
    def getState(self):
        return self.lista
class Caretaker:
    def __init__(self,originator:Originator):
        self.originator=originator
        self.history=[]
    def save_states(self):
        self.history.append(self.originator.save())
    def undo(self):
        if self.history:
            momento=self.history.pop()
            self.originator.restore(momento)
        else:
            print("Nu e nimic de restaurat")
def main():
    colection=[1,2,3,4,5,6]
    originator=Originator(colection)
    caretaker=Caretaker(originator)

    #salvarea starii initiale
    caretaker.save_states()

    originator.f1()
    print("Dupa aplicare primei functii :", originator.getState())

    caretaker.save_states()

    originator.f2()
    print("Dupa aplicarea celei de -a doua functii: ", originator.getState())

    caretaker.save_states()

    caretaker.undo()
    print("Am revenit la o versiune anterioara", originator.getState())
if __name__ == "__main__":
    main()