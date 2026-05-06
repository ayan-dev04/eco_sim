from .organism import Organism
class Plant(Organism):
    def __init__(self, name):
        super().__init__(name, 30)
    def move(self):
        pass
    def act(self, world):
        self.gain_energy(2)
        print(f"[PLANT] {self.name} grows (+2 energy)")