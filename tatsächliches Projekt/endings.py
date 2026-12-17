
import sys

def funny_ending(reason:str) -> str:
    """Im Falle einer Speziellen Antwortmöglichkeit, die riskant ist, 
    wird das gespielt und der Player Stirbt, das System beendet sich"""
    print("---You chose: ", reason, '''and for this you'll have to answer to the gods.---
Have fun, was hella funny to be honest.
You still die though.
-----FUNNY DEATH ENDING-----''' )
    return sys.exit()

