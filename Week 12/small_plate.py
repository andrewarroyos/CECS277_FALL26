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
        return "Sturdy 10 inch paper plate with"

    def area(self):
        """
        Returns the total area of the plate in square inches.
        """
        return 78

    def weight(self):
        """
        Returns the total weight capacity of the plate in ounces.
        """
        return 32

    def count(self):
        """
        Returns 0 since a new plate has no food on it yet.
        """
        return 0
