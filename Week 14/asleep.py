# asleep.py

import state

class Asleep(state.State):
        
    def feed(self, puppy):
        """
        feed for "asleep" state.
        """
        return "The puppy wakes up and comes running to eat."
        
    
    def play(self, puppy):
        """
        play for "asleep" state.
        """
        return "The puppy is asleep. It doesn't want to play right now."
     