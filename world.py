class World:
    def __init__(self):
        self.organisms = []
        self.turn = 1
    def add(self, organism):
        self.organisms.append(organism)
    def remove(self, organism):
        if organism in self.organisms:
            self.organisms.remove(organism)
    def simulate_turn(self):
        print(f"\n{'='*50}")
        print(f"TURN {self.turn}")
        print(f"{'='*50}")

        for organism in self.organisms[:]:
            organism.act(self)

            if not organism.is_alive():
                print(f"[DEAD] {organism.name} has died.")
                self.remove(organism)
        self.turn += 1
    def show(self):
        print(f"\nPopulation: {len(self.organisms)}")
        print("-" * 50)
        for organism in self.organisms:
            print(organism)
        print("-" * 50)