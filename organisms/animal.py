from .organism import Organism
class Animal(Organism):
    def __init__(self, name, energy, speed):
        super().__init__(name, energy)
        self.speed = speed
    def move(self):
        return f"moves {self.speed} steps"