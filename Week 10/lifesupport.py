from system import System
from reactor import Reactor

class LifeSupport(System):
    """
    Represents the station's life support system
    Manages and restores oxygen levels
    """

    def __init__(self):
        """
        Initializes the station's oxygen levels
        """

        self._oxygen = 80
    
    @property
    def oxygen(self):
        """
        Returns:
            the current oxygen level
        """
        return self._oxygen
    
    def repair(self):
        """
        repairs life support if enough reactor power is available.
        consumes 15 power, adds 5 heat and restores 20 oxygen

        Returns:
            string describing the result
        """

        #access the shared Reactor using the Singleton pattern 
        reactor = Reactor()

        #only repair if the Reactor has enough power
        if reactor.power >= 15:
            reactor.consume_power(15)
            reactor.heat(5)

            #restore oxygen without exceeding 100
            self._oxygen = min(100, self._oxygen + 20)

            return "Life Support has been improved."
        
        # failed repair does not change any station values
        return "Insufficient reactor power!"
    
    def consume(self, amt):
        """
        Decreases oxygen without going below 0.
        """
        self._oxygen = max(0, self._oxygen - amt)
