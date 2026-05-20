from ex1.ft_garden_data import Plant

class LivingPlant(Plant):
	def	__init__(self, name: str, height: int, age: int, growth_rate: float, aging_factor: int = 1) ->None:
		super().__init__(name, float(height), age)
		self.growth_rate = growth_rate
		self.aging_factor = aging_factor

	def grow(self) -> None:
		self.height += self.growth_rate
		self.height = round(self.height, 1)

	def	age_plant(self) -> None:
		self.age += self.aging_factor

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

