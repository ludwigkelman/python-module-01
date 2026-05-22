class Plant():
	def __init__(self, name: str, height: float, age: float) -> None:
		self.name = name
		
		if height < 0:
			print(f"{self.name}: Error, height can't be negative")
			self._height = 12
		else:
			self._height = height

		if age < 0:
			print(f"{self.name}: Error, age can't be negative")
			self._age = 10
		else:
			self._age = age

	def set_height(self, height) -> None:
		if height < 0:
			print(f"{self.name}: Error, height can't be negative")
			print("Height update rejected")
		else:
			self._height = height
			print(f"Height updated: {self._height}cm")

	def get_height(self) -> float:
		return self._height

	def set_age(self, age) -> None:
		if age < 0:
			print(f"{self.name}: Error, age can't be negative")
			print("Age update rejected")
		else:
			self._age = age
			print(f"Age updated: {self._age}cm")

	def get_height(self) -> float:
		return self._age

	def show(self) -> None:
		print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")

def main() -> None:
	print("=== Garden Security System ===")
	
	rose = Plant("Rose", 15.7, 10)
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

