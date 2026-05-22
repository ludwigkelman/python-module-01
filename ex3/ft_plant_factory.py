from ex2.ft_plant_growth import LivingPlant

def main() -> None:
	print("=== Plant Factory Output ===")

	plant_data: list[tuple[str, float, int, float]] = [
        	("Saguaro", 2.0, 10, 0.9),
		("Boston Fern", 30.0, 2, 1.2),
		("White Oak", 15.0, 50, 1.4),
		("Rose", 12.0, 20, 2.0),
		("Sunflower", 25.0, 15, 0.6),
	]

	plants: list[LivingPlant] = [
		LivingPlant(name, height, age_plant, growth_rate)
		for name, height, age_plant, growth_rate in plant_data
	]

	for plant in plants:
		print("Created: ", end=" ")
		plant.show()

if __name__ == "__main__":
	main()	
