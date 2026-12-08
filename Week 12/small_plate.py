from plate import Plate


class SmallPlate(Plate):
    """
    A small, sturdy 10 inch paper plate - the base (undecorated) component that food is
    stacked on top of.
    """

    def description(self):
        """
        Returns the description of the empty plate.
        """
        # starting text that the food items get added onto
        return "Sturdy 10 inch paper plate with"

    def area(self):
        """
        Returns the total area of the plate in square inches.
        """
        # full area of an empty plate (in square inches)
        return 78

    def weight(self):
        """
        Returns the total weight capacity of the plate in ounces.
        """
        # full weight capacity of an empty plate (in ounces)
        return 32

    def count(self):
        """
        Returns 0 since a new plate has no food on it yet.
        """
        # empty plate - no food items yet
        return 0
