import abc
from plate import Plate


class PlateDecorator(Plate, abc.ABC):
    """
    Abstract decorator for a Plate. It wraps another Plate (either a
    concrete plate or another decorator) and forwards every call to it.
    Food subclasses then add their own effect on top of the result.

    Attributes:
        _plate (Plate): the plate object being decorated.
    """

    def __init__(self, p):
        """
        Stores the plate being decorated.
        Args:
            p (Plate): the plate (or already-decorated plate) to wrap.
        """
        # keep a reference to the plate this decorator wraps
        self._plate = p

    def description(self):
        """
        Returns the description of the wrapped plate.
        """
        # pass the call along to the wrapped plate
        return self._plate.description()

    def area(self):
        """
        Returns the remaining area of the wrapped plate.
        """
        # pass the call along to the wrapped plate
        return self._plate.area()

    def weight(self):
        """
        Returns the remaining weight capacity of the wrapped plate.
        """
        # pass the call along to the wrapped plate
        return self._plate.weight()

    def count(self):
        """
        Returns the number of food items on the wrapped plate.
        """
        # pass the call along to the wrapped plate
        return self._plate.count()
