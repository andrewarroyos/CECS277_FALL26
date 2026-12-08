from plate_decorator import PlateDecorator


class Pie(PlateDecorator):
    """
    Decorator that adds a serving of Pie to a plate.
    A serving takes up 19 square inches and weighs 8 ounces.
    """

    def description(self):
        """
        Returns the plate's description with Pie added to it.
        """
        # first food on the plate doesn't need "and" in front of it
        if super().count() == 0:
            return super().description() + " Pie"
        # otherwise join it to the earlier food with "and"
        return super().description() + " and Pie"

    def area(self):
        """
        Returns the plate's remaining area minus the area of the Pie.
        """
        # Pie uses up some of the remaining space
        return super().area() - 19

    def weight(self):
        """
        Returns the plate's remaining weight capacity minus the weight of the Pie.
        """
        # Pie uses up some of the remaining weight capacity
        return super().weight() - 8

    def count(self):
        """
        Returns the plate's item count plus one for the Pie.
        """
        # one more food item on the plate
        return super().count() + 1
