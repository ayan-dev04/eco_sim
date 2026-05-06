from .animal import Animal
from .herbivore import Herbivore
class Carnivore(Animal):
    def __init__(self, name):
        super().__init__(name, 80, 3)
    def act(self, world):
        self.lose_energy(8)
        prey = None
        for organism in world.organisms:
            if isinstance(organism, Herbivore):
                prey = organism
                break
        if prey:
            world.remove(prey)
            self.gain_energy(30)
            print(
                f"[CARNIVORE] {self.name} {self.move()} and hunted {prey.name} (+30 energy)"
            )
        else:
            print(
                f"[CARNIVORE] {self.name} {self.move()} but found no prey (-8 energy)"
            )