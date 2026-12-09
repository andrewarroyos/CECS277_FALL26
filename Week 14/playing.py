# playing.py

import state

class Playing(state.State):
        
    def feed(self, puppy):
        """
        feed for "playing" state.
        """
        return "The puppy is too busy playing with the ball to eat right now."
    
    def play(self, puppy):
        """
        play for "playing" state.
        """
        return "You throw the ball again and the puppy excitedly chases it."
        
        