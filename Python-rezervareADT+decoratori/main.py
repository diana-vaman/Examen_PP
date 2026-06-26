from functools import wraps

class Camera:
    def __init__(self, numar, tip, pret):
        self.numar = numar
        self.tip = tip
        self.pret = pret
        self.bar_consum = 0 # Initializam consumul cu 0 pentru siguranta

    def __str__(self):
        return f"Camera {self.numar}, de tip {self.tip}, pret {self.pret} RON/noapte"

# 1. DECORATORUL (Adauga taxa de bar peste pretul de baza)
def bar_decorator(func):
    @wraps(func)
    def wrapper(self_rezervare, *args, **kwargs):
        # Executam calculul de baza (zile * pret_camera)
        pret_de_baza = func(self_rezervare, *args, **kwargs)
        
        # Adaugam functionalitatea suplimentara (barul)
        pret_final = pret_de_baza + self_rezervare.camera.bar_consum
        
        print(f"-> S-a aplicat taxa de bar: +{self_rezervare.camera.bar_consum} RON")
        return pret_final
    return wrapper

# 2. CLASA REZERVARE
class Rezervare:
    def __init__(self, camera, nume, zile):
        self.camera = camera
        self.nume = nume
        self.zile = zile

    # Aplicam decoratorul pe functia de baza
    @bar_decorator
    def calculeaza_pret_total(self):
        print("-> Se calculeaza pretul de baza al camerei...")
        return self.camera.pret * self.zile

# 3. EXECUTIA
def main():
    # Cream camera si setam o valoare pentru minibar
    camera = Camera(100, 2, 200)
    camera.bar_consum = 50 
    
    # Cream rezervarea
    rezervare = Rezervare(camera, "Ion", 2)
    
    print(f"--- Factura pentru clientul {rezervare.nume} ---")
    print(camera)
    
    # AICI este cheia: Trebuie sa APELAM metoda care are decoratorul pe ea
    pret_final = rezervare.calculeaza_pret_total()
    
    print(f"Total de plata: {pret_final} RON")

if __name__ == "__main__":
    main()