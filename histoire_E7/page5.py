from ASCII.ascii_door import ascii_door
from OUTILS.display import *


def page5(gameState: dict)->int:
    res:int = 6

    display("Dungeon Master: bye bye, " + gameState["name"] + ". Try to come back out in one piece!")
    ascii_door()

    display("You can smell the humidity of the cave; there is no way back now.")
    return res