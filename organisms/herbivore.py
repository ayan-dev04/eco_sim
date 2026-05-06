from .animal import Animal
from .plant import Plant

class Herbivore(Animal):
    def __init__(self, name):
        super().__init__(name, 50, 2)
    def act(self, world):
        self.lose_energy(5)
        food = None
        for organism in world.organisms:
            if isinstance(organism, Plant):
                food = organism
                break
        if food:
            world.remove(food)
            self.gain_energy(20)
            print(
                f"[HERBIVORE] {self.name} {self.move()} and ate {food.name} (+20 energy)"
            )
        else:
            print(
                f"[HERBIVORE] {self.name} {self.move()} but found no food (-5 energy)"
            )