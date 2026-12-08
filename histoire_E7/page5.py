from ASCII.ascii_door import ascii_door
from OUTILS.display import *


def page5(gameState: dict)->int:
    res:int = 6
    ascii_door()

    display("You can smell the humidity of the cave; there is no way back now.")
    return res