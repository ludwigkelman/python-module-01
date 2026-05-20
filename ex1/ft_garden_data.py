class Plant:
	def __init__(self, name: str, height: int, age: int) -> None:
		self.name = name
		self.height = height
		self.age = age

	def show(self) -> None:
		print(f"{self.name.capitalize()}: {self.height}cm, {self.age} days old")

def main() -> None:
	cactus = Plant("Saguaro", 2, 10)
	fern = Plant("Boston Fern", 30, 2)
	oak = Plant("White Oak", 15, 50)

	cactus.show()
	fern.show()
	oak.show()

if __name__ == "__main__":
	main()
