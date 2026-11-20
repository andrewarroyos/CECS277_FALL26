from system import System
from reactor import Reactor

class Shields(System):
    """
    represents the stations shields, manages shiled strength and repairs damage
    """

    def __init__(self):
        """
        Initializes the station's shield strength
        """
        self._shields = 50
    
    @property
    def shields(self):
        """
        Returns the current shield strength.
        """
        return self._shields
    
    def repair(self):
        """
        repairs shields if enough reactor power is available but it consumes
        20 power, adds 5 heat and restores 25 to shields

        Returns:
            a string describing the result
        """
        # access the shared Reactor using the Singleton pattern
        reactor = Reactor()

        #check if enough reactor power is available
        if reactor.power >= 20:
            reactor.consume_power(20)
            reactor.heat(5)

            #restore shields without exceeding the max of 100
            self._shields = min(100, self._shields + 25)

            return "Shields have been improved."
        
        #no changes are made if there is insufficient power
        return "Insufficient reactor power!"
    
    def damage(self, amt):
        """
        decreases shield strength without going below 0
        """
        self._shields = max(0, self._shields - amt)