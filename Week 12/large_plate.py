from plate import Plate


class LargePlate(Plate):
    """
    A large, flimsy 12 inch paper plate - the base (undecorated) component that food is
    stacked on top of.
    """

    def description(self):
        """
        Returns the description of the empty plate.
        """
        return "Flimsy 12 inch paper plate with"

    def area(self):
        """
        Returns the total area of the plate in square inches.
        """
        return 113

    def weight(self):
        """
        Returns the total weight capacity of the plate in ounces.
        """
        return 24

    def count(self):
        """
        Returns 0 since a new plate has no food on it yet.
        """
        return 0
