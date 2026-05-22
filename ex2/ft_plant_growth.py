from ex1.ft_garden_data import Plant

class LivingPlant(Plant):
	def	__init__(self, name: str, height: float, age_plant: int, growth_rate: float, aging_factor: int = 1) ->None:
		super().__init__(name, height, age_plant)
		self.growth_rate = growth_rate
		self.aging_factor = aging_factor

	def grow(self) -> None:
		self.height += self.growth_rate
		self.height = round(self.height, 1)

	def	age(self) -> None:
		self.age_plant += self.aging_factor

	def show(self) -> None:
		print(f"{self.name.capitalize()}: {self.height}cm, {self.age_plant} days old")

def main() -> None:
	cactus = LivingPlant("Saguaro", 2.0, 10, 0.8)
	week = 8;
	print("=== Garden Plant Growth ===")
	cactus.show()
	for i in range(1, week):	
		print(f"=== Day {i} ===")
		cactus.grow()
		cactus.age()
		cactus.show()
	print(f"Growth this week: {round(cactus.growth_rate * (week - 1), 1)}cm")
		
if __name__ == "__main__":
	main()	
