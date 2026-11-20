import abc
class System(abc.ABC):
    """
    Abstract interface for the space station's systems.
    """

    @abc.abstractmethod
    def repair(self):
        """
        Repairs a station system
        """
        # remember that Subclasses will provide their own repair implementations
        # its not needed for this clas
        pass
