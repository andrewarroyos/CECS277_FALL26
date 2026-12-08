# puppy.py

import state
import asleep
import playing
import eating

class Puppy:
    
    def __init__(self, state, feeds, plays):
        """
        initializes the state to the asleep state, and then initializes the number of feeds and plays.
        """
        self._state = asleep.Asleep
        self._feeds: int = 0
        self._plays: int = 0
    
    def change_state(self, new_state):
        """
        updates the puppy's state to the new state.
        """
        self._state = new_state
        
    def throw_ball(self):
        """
        calls the play method for whichever state the puppy is in.
        """
        self._state.play()
        
    def give_food(self):
        """
        calls the feed method for whichever state the puppy is in.
        """
        self._state.feed()
    
    def inc_feeds(self):
        """
        increments the number of times the puppy has been fed in a row.
        """
        self._feeds += 1
        
    def inc_plays(self):
        """
        increments the number of times the puppy has played in a row.
        """
        self._plays += 1
        
    def reset(self):
        """
        reinitializes the feeds and plays attributes.
        """
        self._feeds = 0
        self._plays = 0
        