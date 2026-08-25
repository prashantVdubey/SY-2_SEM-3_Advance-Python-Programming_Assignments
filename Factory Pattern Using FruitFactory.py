class Apple:
    def display_name(self):
        print("Fruit: Apple")


class Mango:
    def display_name(self):
        print("Fruit: Mango")


class Orange:
    def display_name(self):
        print("Fruit: Orange")


class FruitFactory:
    @staticmethod
    def create_fruit(fruit_type):
        if fruit_type.lower() == "apple":
            return Apple()
        elif fruit_type.lower() == "mango":
            return Mango()
        elif fruit_type.lower() == "orange":
            return Orange()
        else:
            return None


# Taking input from user
fruit_type = input("Enter fruit name (Apple/Mango/Orange): ")

# Factory creates the required object
fruit = FruitFactory.create_fruit(fruit_type)

# Display fruit name
if fruit is not None:
    fruit.display_name()
else:
    print("Invalid fruit type.")