from plate_decorator import PlateDecorator


class Stuffing(PlateDecorator):
    """
    Decorator that adds a serving of Stuffing to a plate.
    A serving takes up 18 square inches and weighs 7 ounces.
    """

    def description(self):
        """
        Returns the plate's description with Stuffing added to it.
        """
        # first food on the plate doesn't need "and" in front of it
        if super().count() == 0:
            return super().description() + " Stuffing"
        return super().description() + " and Stuffing"

    def area(self):
        """
        Returns the plate's remaining area minus the area of the Stuffing.
        """
        return super().area() - 18

    def weight(self):
        """
        Returns the plate's remaining weight capacity minus the weight of the Stuffing.
        """
        return super().weight() - 7

    def count(self):
        """
        Returns the plate's item count plus one for the Stuffing.
        """
        return super().count() + 1
