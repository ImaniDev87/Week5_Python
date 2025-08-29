# Assignment 1 & 2: Class Design and Polymorphism Challenge

# Base class for all vehicles
class Vehicle:
    """
    A base class to represent a generic vehicle.
    It includes a constructor to initialize common attributes and methods for
    displaying information and a default 'move' action.
    """
    def __init__(self, make, model, year):
        # Using a constructor to initialize object attributes
        self.make = make
        self.model = model
        self.year = year
        self._speed = 0  # Encapsulation: a protected attribute

    def display_info(self):
        """Prints the general information about the vehicle."""
        print(f"Vehicle: {self.year} {self.make} {self.model}")

    def move(self):
        """A default move method that will be overridden by subclasses."""
        print("The vehicle is moving.")

    def accelerate(self, speed_increase):
        """A method to change the vehicle's speed."""
        self._speed += speed_increase
        print(f"The {self.model} is now moving at a speed of {self._speed} km/h.")

# Child class inheriting from Vehicle
class Car(Vehicle):
    """
    A class to represent a car, inheriting from the Vehicle class.
    It adds a specific attribute and a unique 'move' method.
    """
    def __init__(self, make, model, year, num_doors):
        # Call the parent class's constructor
        super().__init__(make, model, year)
        # Add a new attribute specific to the Car class
        self.num_doors = num_doors

    # Polymorphism: Overriding the 'move' method
    def move(self):
        """Defines a unique move action for a Car."""
        print(f"Driving the {self.make} {self.model}. Vroom vroom!")

    def display_info(self):
        """
        Overrides the parent's method to include car-specific information.
        """
        super().display_info()
        print(f"Number of doors: {self.num_doors}")

# Another child class for the Polymorphism Challenge
class Plane(Vehicle):
    """
    A class to represent a plane, inheriting from Vehicle.
    It adds a specific attribute and a unique 'move' method.
    """
    def __init__(self, make, model, year, max_altitude):
        # Call the parent class's constructor
        super().__init__(self, make, model, year)
        # Add a new attribute specific to the Plane class
        self.max_altitude = max_altitude

    # Polymorphism: Overriding the 'move' method
    def move(self):
        """Defines a unique move action for a Plane."""
        print(f"Flying the {self.make} {self.model}. We have lift off! ✈️")

# Another child class to further demonstrate polymorphism
class Boat(Vehicle):
    """
    A class to represent a boat, inheriting from Vehicle.
    It adds a specific attribute and a unique 'move' method.
    """
    def __init__(self, make, model, year, engine_type):
        super().__init__(make, model, year)
        self.engine_type = engine_type

    # Polymorphism: Overriding the 'move' method
    def move(self):
        """Defines a unique move action for a Boat."""
        print(f"Sailing the {self.make} {self.model}. All aboard! ⛵")

# --- Demonstration of the Classes ---
if __name__ == "__main__":
    print("--- Creating and demonstrating a Car object ---")
    my_car = Car("Toyota", "Camry", 2022, 4)
    my_car.display_info()
    my_car.move()  # This will print "Driving..."
    my_car.accelerate(50)
    print("-" * 30)

    print("\n--- Creating and demonstrating a Plane object ---")
    my_plane = Plane("Boeing", "747", 1990, 41000)
    my_plane.display_info()
    my_plane.move()  # This will print "Flying..."
    my_plane.accelerate(800)
    print("-" * 30)

    print("\n--- Creating and demonstrating a Boat object ---")
    my_boat = Boat("Catalina", "320", 2005, "Outboard")
    my_boat.display_info()
    my_boat.move()  # This will print "Sailing..."
    my_boat.accelerate(20)
    print("-" * 30)