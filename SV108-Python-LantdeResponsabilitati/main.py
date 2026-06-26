
class Handler:
    def __init__(self,next):
        self.nextHandler=next
    def process(self,messages,next):
        pass
class gardian(Handler):
    def process(self, messages:str,level:int):
        print("cererea a fost inregistrata:",messages)
        if(level==5):
            print("Gardianul a procesat cererea ",messages)
        else:
            if(self.nextHandler!=None):
                print("gardianul a pasat cererea")
                self.nextHandler.process(messages,level)
class politie(Handler):
    def process(self, messages:str,level:int):
        print("cererea a fost inregistrata:",messages)
        if(level==4):
            print("politia a procesat cererea ",messages)
        else:
            if(self.nextHandler!=None):
                print("politia a pasat cererea")
                self.nextHandler.process(messages,level)
class sri(Handler):
    def process(self, messages:str,level:int):
        print("cererea a fost inregistrata:",messages)
        if(level==3):
            print("sri a procesat cererea ",messages)
        else:
            if(self.nextHandler!=None):
                print("sri a pasat cererea")
                self.nextHandler.process(messages,level)
class sie(Handler):
    def process(self, messages:str,level:int):
        print("cererea a fost inregistrata:",messages)
        if(level==2):
            print("sie a procesat cererea ",messages)
        else:
            if(self.nextHandler!=None):
                print("sie a pasat cererea")
                self.nextHandler.process(messages,level)
class csat(Handler):
    def process(self, messages:str,level:int):
        print("cererea a fost inregistrata:",messages)
        if(level==1):
            print("csat a procesat cererea ",messages)
        else:
            if(self.nextHandler!=None):
                print("csat a pasat cererea")
                self.nextHandler.process(messages,level)
class nato(Handler):
    def process(self, messages:str,level:int):
        print("cererea a fost inregistrata:",messages)
        if(level==0):
            print("nato a procesat cererea ",messages)
        else:
            if(self.nextHandler!=None):
                print("nato a pasat cererea")
                self.nextHandler.process(messages,level)
def main():
    ap1=nato(None)
    ap2=csat(ap1)
    ap3=sie(ap2)
    ap4=sri(ap3)
    ap5=politie(ap4)
    ap5.process("Atac cu mitraliere", 0)
    ap3.process("Atac armat",2)
if __name__=="__main__":
    main()