# asleep.py

import state
import eating

class Asleep(state.State):
        
    def feed(self, puppy):
        """
        feed for "asleep" state. Wakes the puppy, counts the first feed, and moves it to the eating state.
        """
        puppy.inc_feeds()
        puppy.change_state(eating.Eating())
        return "The puppy wakes up and comes running to eat."
        
    
    def play(self, puppy):
        """
        play for "asleep" state.
        """
        return "The puppy is asleep. It doesn't want to play right now."
     