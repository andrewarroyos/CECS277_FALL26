# state.py - interface

import abc

class State(abc.ABC):
    """
    Interface to be overridden by subclasses. No code.
    """
    
    @abc.abstractmethod
    def feed(self, puppy):
        pass
    
    @abc.abstractmethod
    def play(self, puppy):
        pass