class Puppy:
    
    def __init__(self, state, feeds, plays):
        """
        initializes the state to the asleep state, and then initializes the number of feeds and plays.
        """
        self._state = state
        self._feeds = feeds
        self._plays = plays
    
    def change_state(self):
        """
        updates the puppy's state to the new state.
        """
        
    def throw_ball(self):
        """
        calls the play method for whichever state the puppy is in.
        """
        
    def give_food(self):
        """
        calls the feed method for whichever state the puppy is in.
        """
    
    def inc_feeds(self):
        """
        increments the number of times the puppy has been fed in a row.
        """
        
    def inc_plays(self):
        """
        increments the number of times the puppy has played in a row.
        """
        
    def reset(self):
        """
        reinitializes the feeds and plays attributes.
        """
        
        