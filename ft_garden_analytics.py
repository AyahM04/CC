class Plant:
    def __init__(self, name: str, height: int):
        self.name = name
        self.height = height

    def grow(self, amount: int = 1):
        self.height += amount
        print(f"{self.name} grew {amount}cm")

    def __str__(self):
        return f"{self.name}: {self.height}cm"


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, flower_color: str):
        super().__init__(name, height)
        self.flower_color = flower_color

    def __str__(self):
        return (
            f"{self.name}: {self.height}cm, "
            f"{self.flower_color} flowers (blooming)"
        )


class PrizeFlower(FloweringPlant):
    def __init__(self, name: str, height: int, flower_color: str, points: int):
        super().__init__(name, height, flower_color)
        self.prize_points = points

    def __str__(self):
        return (
            f"{self.name}: {self.height}cm, {self.flower_color} "
            f"flowers (blooming), Prize points: {self.prize_points}"
        )


class GardenManager:
    _total_gardens = 0

    class GardenStats:
        @staticmethod
        def calculate_score(plants):
            score = sum(p.height for p in plants)
            for p in plants:
                if isinstance(p, PrizeFlower):
                    score += p.prize_points
            score += (len(plants) * 10)
            return score

    def __init__(self, owner_name: str):
        self.owner = owner_name
        self.plants = []
        self.total_growth = 0
        GardenManager._total_gardens += 1

    def add_plant(self, plant: Plant):
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.owner}’s garden")

    def grow_all(self, amount: int = 1):
        print(f"{self.owner} is helping all plants grow...")
        for plant in self.plants:
            plant.grow(amount)
            self.total_growth += amount

    def generate_report(self):
        print(f"=== {self.owner}’s Garden Report ===")
        print("Plants in garden:")
        reg, flow, prize = 0, 0, 0
        for p in self.plants:
            print(f"- {p}")
            if isinstance(p, PrizeFlower):
                prize += 1
            elif isinstance(p, FloweringPlant):
                flow += 1
            else:
                reg += 1
        print(
            f"Plants added: {len(self.plants)}, "
            f"Total growth: {self.total_growth}cm"
        )
        print(
            f"Plant types: {reg} regular, {flow} flowering, "
            f"{prize} prize flowers"
        )

    @classmethod
    def create_garden_network(cls, names: list):
        return [cls(name) for name in names]

    @staticmethod
    def validate_height(height: int):
        return height > 0


if __name__ == "__main__":
    print("=== Garden Management System Demo ===")
    alice = GardenManager("Alice")
    alice.add_plant(Plant("Oak Tree", 100))
    alice.add_plant(FloweringPlant("Rose", 25, "red"))
    alice.add_plant(PrizeFlower("Sunflower", 50, "yellow", 10))
    alice.grow_all(1)
    alice.generate_report()
    is_valid = GardenManager.validate_height(10)
    print(f"Height validation test: {is_valid}")
    a_score = GardenManager.GardenStats.calculate_score(alice.plants)
    bob = GardenManager("Bob")
    bob.plants.append(Plant("Hidden Shrub", 82))
    b_score = GardenManager.GardenStats.calculate_score(bob.plants)
    print(f"Garden scores - Alice: {a_score}, Bob: {b_score}")
    print(f"Total gardens managed: {GardenManager._total_gardens}")
