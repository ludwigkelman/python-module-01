class Plant:
	def __init__(self, name: str, height: float, age_plant: int) -> None:
		self.name = name
		self.height = height
		self.age_plant = age_plant

	def show(self) -> None:
		print(f"{self.name.capitalize()}: {self.height:g}cm, {self.age_plant} days old")

def main() -> None:
	print("=== Garden Plant Registry ===")
	cactus: Plant = Plant("Saguaro", 2, 10)
	fern: Plant = Plant("Boston Fern", 30, 2)
	oak: Plant = Plant("White Oak", 15, 50)

	cactus.show()
	fern.show()
	oak.show()

if __name__ == "__main__":
	main()
