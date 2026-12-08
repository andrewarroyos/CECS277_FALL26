import abc


class Plate(abc.ABC):
    """
    Interface for a paper plate. Every plate (and every food decorator
    wrapped around a plate) can describe itself and report how much
    space and weight it has left, and how many food items it holds.
    """

    @abc.abstractmethod
    def description(self):
        """
        Returns a string description of the plate and what is on it.
        """
        # no code here - each subclass provides its own version
        pass

    @abc.abstractmethod
    def area(self):
        """
        Returns the remaining square inches the plate can hold.
        """
        # no code here - each subclass provides its own version
        pass

    @abc.abstractmethod
    def weight(self):
        """
        Returns the remaining number of ounces the plate can hold.
        """
        # no code here - each subclass provides its own version
        pass

    @abc.abstractmethod
    def count(self):
        """
        Returns the number of food items the plate is currently holding.
        """
        # no code here - each subclass provides its own version
        pass
