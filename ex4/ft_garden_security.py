class Plant():
	def __init__(self, name: str, height: float, age: float) -> None:
		self.name = name
		
		if height < 0:
			print(f"{self.name}: Error, height can't be negative")
			self.height = 12
		else:
			self.height = height

		if age < 0:
			print(f"{self.name}: Error, age can't be negative")
			self.age = 10
		else:
			self.age = age

	def set_height(self, height) -> None:
		if height < 0:
			print(f"{self.name}: Error, height can't be negative")
			print("Height update rejected")
		else:
			self.height = height
			print(f"Height updated: {self.height}cm")

	def get_height(self) -> float:
		return self.height

	def set_age(self, age) -> None:
		if age < 0:
			print(f"{self.name}: Error, age can't be negative")
			print("Age update rejected")
		else:
			self.age = age
			print(f"Age updated: {self.age}cm")

	def get_height(self) -> float:
		return self.age

	def show(self) -> None:
		print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")

def main() -> None:
	print("=== Garden Security System ===")
	
	rose = Plant("Rose", 15, 10)
	print("Plant created: ", end=" ")
	rose.show()
	print()

	rose.set_height(25)
	rose.set_age(30)
	print()

	rose.set_height(-25)
	rose.set_age(-30)
	print()

	print("Current state: ", end=" ")
	rose.show()

if __name__== "__main__":
	main()	

