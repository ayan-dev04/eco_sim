from organisms.plant import Plant
from organisms.herbivore import Herbivore
from organisms.carnivore import Carnivore
from world import World

world = World()
world.add(Plant("Grass"))
world.add(Plant("Tree"))
world.add(Herbivore("Deer"))
world.add(Herbivore("Rabbit"))
world.add(Carnivore("Tiger"))
world.add(Carnivore("Lion"))

for i in range(3):
    world.show()
    world.simulate_turn()



