import tkinter as tk
import copy
from abc import ABC, abstractmethod
class CaruciorPrototip(ABC):
    @abstractmethod
    def clone(self):
        pass
class Carucior(CaruciorPrototip):
    def __init__(self,x,y,width=100,height=50):
        self.x=x
        self.y=y
        self.width=width
        self.height=height
    def clone(self):
        return copy.deepcopy(self)
class Desenator:
    def __init__(self,canvas):
        self.canvas=canvas
    def deseneaza(self,carucior):
        self.canvas.create_rectangle(carucior.x,carucior.y,
                                     carucior.x+carucior.width,
                                     carucior.y+carucior.height,
                                     outline="red",
                                     fill="")
    def deseneazaCarucioare(self,carucioare):
        for carucior in carucioare:
            self.deseneaza(carucior)
if __name__=="__main__":
    root=tk.Tk()
    root.title("Carucioare")
    canvas=tk.Canvas(root,width=400,height=400)
    canvas.pack()
    carucior1=Carucior(50,50)
    carucior2=carucior1.clone()
    carucior2.x, carucior2.y=100,100
    carucior3=carucior1.clone()
    carucior3.x, carucior3.y=200,200

    desenator=Desenator(canvas)
    desenator.deseneazaCarucioare([carucior1,carucior2,carucior3])
    root.mainloop()