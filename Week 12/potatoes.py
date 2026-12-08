from plate_decorator import PlateDecorator


class Potatoes(PlateDecorator):
    """
    Decorator that adds a serving of Potatoes to a plate.
    A serving takes up 18 square inches and weighs 6 ounces.
    """

    def description(self):
        """
        Returns the plate's description with Potatoes added to it.
        """
        # first food on the plate doesn't need "and" in front of it
        if super().count() == 0:
            return super().description() + " Potatoes"
        # otherwise join it to the earlier food with "and"
        return super().description() + " and Potatoes"

    def area(self):
        """
        Returns the plate's remaining area minus the area of the Potatoes.
        """
        # Potatoes uses up some of the remaining space
        return super().area() - 18

    def weight(self):
        """
        Returns the plate's remaining weight capacity minus the weight of the Potatoes.
        """
        # Potatoes uses up some of the remaining weight capacity
        return super().weight() - 6

    def count(self):
        """
        Returns the plate's item count plus one for the Potatoes.
        """
        # one more food item on the plate
        return super().count() + 1
