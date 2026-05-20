from ex1.ft_garden_data import Plant

def main() -> None:
	print("=== Plant Factory Output ===")

	plants = [
        Plant("Saguaro", 2, 10),
        Plant("Boston Fern", 30, 2),
        Plant("White Oak", 15, 50),
        Plant("Rose", 12, 20),
        Plant("Sunflower", 25, 15),
    ]

	for plant in plants:
		print("Created: ", end=" ")
		plant.show()

if __name__ == "__main__":
	main()	
