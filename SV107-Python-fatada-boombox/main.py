from datetime import datetime

class RecordMemory:
    fisier: str = "memory.txt"
    
    def save(self, stringStarted, stringStopped):
        try:
            f = open(self.fisier, "a")
            f.write(stringStarted + " " + stringStopped + "\n")
            f.close()
        except Exception as e:
            print(f"Eroare la scriere: {e}")
        finally:
            print("Am salvat inregistrarea")

class Sound:
    def __init__(self, maxsound: int):
        self.maxSound = maxsound or 20
        self.volum = 0
        
    def set_volume(self, volum):
        self.volum = volum
        print(f"Volumul a fost setat la {self.volum}")

class Video:
    def __init__(self):
        self.speed = 1
        self.volum = Sound(10)
        
    def volume(self, volum: int):
        self.volum.set_volume(volum)
        
    def fastFW(self, viteza: float):
        self.speed = viteza
        print(f"Viteza a fost setata la {self.speed}")
        
    def play(self):
        print("Videoclipul merge")

class ScreenRecord:
    def __init__(self, maxTime: int, recording: bool):
        self.maxTime = maxTime
        self.recording = recording
        self.memorie = RecordMemory()
        self.stringStart = ""
        self.stringStop = ""
        
    def record(self):
        print("Am inceput inregistrarea")
        contorSec: int = 0
        self.recording = True
        self.stringStart = "Recording started at " + str(datetime.now())
        print(self.stringStart)
        
        while contorSec < self.maxTime:
            contorSec += 1
            
        self.stringStop = "Recording stop at " + str(datetime.now())
        print(self.stringStop)
        self.recording = False
        
    def saveRecord(self):
        self.memorie.save(self.stringStart, self.stringStop)

# --- CLASA FAȚADĂ (FACADE) ---
class BoomBox:
    def __init__(self):
        self.screenRecord = ScreenRecord(10, False)
        self.video = Video()
        
    def play(self):
        self.video.play()
        
    def record(self):
        self.screenRecord.record()
        
    def save(self):
        self.screenRecord.saveRecord()
        
    def fastFW(self, viteza: float):
        self.video.fastFW(viteza)
        
    def volume(self, volum: int):
        self.video.volume(volum)

# --- EXECUȚIA ---
def main():
    box = BoomBox()
    box.record()
    box.save()
    box.volume(3)
    box.play()
    box.fastFW(2.5)

if __name__ == "__main__":
    main()