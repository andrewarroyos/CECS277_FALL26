from plate_decorator import PlateDecorator


class Turkey(PlateDecorator):
    """
    Decorator that adds a serving of Turkey to a plate.
    A serving takes up 15 square inches and weighs 4 ounces.
    """

    def description(self):
        """
        Returns the plate's description with Turkey added to it.
        """
        # first food on the plate doesn't need "and" in front of it
        if super().count() == 0:
            return super().description() + " Turkey"
        # otherwise join it to the earlier food with "and"
        return super().description() + " and Turkey"

    def area(self):
        """
        Returns the plate's remaining area minus the area of the Turkey.
        """
        # Turkey uses up some of the remaining space
        return super().area() - 15

    def weight(self):
        """
        Returns the plate's remaining weight capacity minus the weight of the Turkey.
        """
        # Turkey uses up some of the remaining weight capacity
        return super().weight() - 4

    def count(self):
        """
        Returns the plate's item count plus one for the Turkey.
        """
        # one more food item on the plate
        return super().count() + 1
