from system import System
from reactor import Reactor

class Cooling(System):
    """
    Represents the stations cooling system. it uses reactor power to lower it's temperature
    """

    def repair(self):
        """
        Repairs the cooling system if enough power is available..
        it consumes 10 power and reduces temp by 25
        
        Return:
            a string describing the result
        """
        #Access the existing Reactor through the Singleton pattern
        reactor = Reactor()

        # check if there is enough power to perform the repair
        if reactor.power >= 10:
            reactor.consume_power(10)
            reactor.cool(25)
            return "Cooling systems have been improved."
        
        # do not change anything if there isn't enough power
        return "Insufficient reactor power!"
        