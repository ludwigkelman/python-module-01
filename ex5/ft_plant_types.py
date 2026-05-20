from ex2.ft_plant_growth import LivingPlant

class Flower(LivingPlant):
	def	__init__(self, name: str, height: int, age: int, growth_rate: float, color: str, aging_factor: int = 1) -> None:
		super().__init__(name, height, age, growth_rate, aging_factor)
		self.color = color
		self.is_blooming = False

	def show(self) -> None:
		print(f"{self.name.capitalize()}: {self.height:.1f}cm, {self.age} days old")
		print(f"Color: {self.color}")
	
	def bloom(self) -> None:
		if self.is_blooming:
			print(f"{self.name.capitalize()} is blooming beautifully!")
			self.is_blooming = False 
		else:
			print(f"{self.name.capitalize()} has not bloomed yet")
			print("[asking the rose to bloom]") 
			self.is_blooming = True

class Tree(LivingPlant):
	def	__init__(self, name: str, height: int, age: int, growth_rate: float, trunk_diameter: float, aging_factor: int = 1) -> None:
		super().__init__(name, height, age, growth_rate, aging_factor)
		self.trunk_diameter = trunk_diameter

	def produce_shade(self) -> None:
		print("[asking the oak to produce shade]")
		print(f"Tree {self.name.capitalize()} now produces a shade of {self.height:.1f}cm long and {self.trunk_diameter:.1f}cm wide.")

	def show(self) -> None:
		print(f"{self.name.capitalize()}: {self.height:.1f}cm, {self.age} days old")
		print(f"Trunk diameter: {self.trunk_diameter:.1f}")

class Vegetable(LivingPlant):
	def	__init__(self, name: str, height: int, age: int, growth_rate: float, harvest_season: str, aging_factor: int = 1, nutritional_value: int = 0) -> None:
		super().__init__(name, height, age, growth_rate, aging_factor)
		self.harvest_season = harvest_season
		self.nutritional_value = nutritional_value

	def grow(self) -> None:
		self.height += self.growth_rate
		self.height = round(self.height, 1)
		self.nutritional_value += 1 

	def	age_plant(self) -> None:
		self.age += self.aging_factor

	def show(self) -> None:
		print(f"{self.name.capitalize()}: {self.height:.1f}cm, {self.age} days old")
		print(f"Harvest season: {self.harvest_season}", end=" ")
		print(f"Nutritional value: {self.nutritional_value}")


def main() -> None:
	print("=== Garden Plant Types ===")
	print("=== Flower")
	rose: Flower = Flower("Rose", 15, 10, 0.8, "red")
	rose.show()
	rose.bloom()
	rose.show()
	rose.bloom()

	print()	
	print("=== Tree")
	oak: Tree = Tree("Oak", 200, 365, 0.8, 5)
	oak.show()
	oak.produce_shade()
	print()

	print("=== Vegetable")
	tomato: Vegetable = Vegetable("Tomato", 5, 10, 0.8, "April")
	tomato.show()
	for i in range(20):
		tomato.age_plant()
		tomato.grow()
	print("[make tomato grow and age for 20 days]")
	tomato.show()

if __name__ == "__main__":
	main()

