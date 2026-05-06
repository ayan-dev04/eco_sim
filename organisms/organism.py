from abc import ABC, abstractmethod
class Organism(ABC):
    def __init__(self, name, energy):
        self.name = name
        self.__energy_level = energy
    def get_energy(self):
        return self.__energy_level
    def lose_energy(self, amount=7):
        self.__energy_level -= amount
        if self.__energy_level <= 0:
            self.__energy_level = 0
    def gain_energy(self, amount):
        self.__energy_level += amount
    def is_alive(self):
        return self.__energy_level > 0
    @abstractmethod
    def move(self):
        pass
    @abstractmethod
    def act(self, world):
        pass
    def __str__(self):
        return f"{self.name} [Energy: {self.__energy_level}]"