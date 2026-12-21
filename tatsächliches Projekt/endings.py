
import sys

def funny_ending(reason:str) -> str:
    """In case of a risky choice, though funny, will kill the player and end the game"""
    print("---You chose: ", reason, '''and for this you'll have to answer to the gods.---
Have fun, it was really funny.
You still die though.
-----FUNNY DEATH ENDING-----''' )
    return sys.exit()

