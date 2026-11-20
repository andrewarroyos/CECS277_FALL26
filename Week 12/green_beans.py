from plate_decorator import PlateDecorator


class GreenBeans(PlateDecorator):
    """
    Decorator that adds a serving of Green Beans to a plate.
    A serving takes up 20 square inches and weighs 3 ounces.
    """

    def description(self):
        """
        Returns the plate's description with Green Beans added to it.
        """
        # first food on the plate doesn't need "and" in front of it
        if super().count() == 0:
            return super().description() + " Green Beans"
        return super().description() + " and Green Beans"

    def area(self):
        """
        Returns the plate's remaining area minus the area of the Green Beans.
        """
        return super().area() - 20

    def weight(self):
        """
        Returns the plate's remaining weight capacity minus the weight of the Green Beans.
        """
        return super().weight() - 3

    def count(self):
        """
        Returns the plate's item count plus one for the Green Beans.
        """
        return super().count() + 1
