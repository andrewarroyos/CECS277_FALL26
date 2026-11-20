class Reactor:
    """
    This is our Singleton class, it manages the station' power and temp
    Note: only one REactor object can exist throughout the program
    """

    # Class variables shared by all Reactor references
    _instance = None
    _initialized = False

    def __new__(cls):
        """
        Creates the Reactor object if one does not already exist
        otherwise it returns the existing object
        """

        # check if a Reactor instance has already been created
        if cls._instance is None:
            # super().__new__(cls) creates the actual object
            # store it so future calls reuse the same object
            cls._instance = super().__new__(cls)
            
        # return the same Reactor object every time
        return cls._instance
    
    def __init__(self):
        """
        Initializes the reactor's power and temperature once
        """

        # __init__ runs whenever Reactor() is called
        # so check whether the object has already been initialized
        if not Reactor._initialized:
            self._power = 100
            self._temperature = 30

            # prevents future calls from resetting these values
            Reactor._initialized = True
    
    @property
    def power(self):
        """
        Return the reactor's current power (this is our getter)
        """

        return self._power
    
    @property
    def temperature(self):
        """
        Return the reactor's current temperature
        """
        return self._temperature
    
    def consume_power(self, amt):
        """
        Subtracts the power while keeping it between 0 and 100
        """
        self._power = max(0, min(100, self._power - amt))

    def generate_power(self):
        """
        Generates 20 power and adds 10 heat.
        """
        self._power = min(100, self._power + 20)
        self.heat(10)

    def cool(self, amt):
        """
        Decreases temperature while keeping it between 0 and 100
        """
        self._temperature = max(0, min(100, self._temperature - amt))

    def heat(self, amt):
        """
        Increases temperature while keeping it between 0 and 100
        """
        self._temperature = max(0, min(100, self._temperature + amt))



