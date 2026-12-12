from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page51(gameState: dict) -> int:
    res: int = 52                 # par défaut : cas non prévu

    display("Hurray, you finally see the end of the floor!")
    display(".............................................")
    display("???: YOU THOUGHT THIS WAS OVER, DID YOU?!")
    display("???: WELL, YOU WILL HAVE TO GET THROUGH ME FIRST, MUAHAHAHAHAHHAHAHAHAHAAHAHAHHAHAHHAHAHHAHAHAHAHHAAAA")
    display("The earth starts trembling...")

    display("A massive figures surges in.")
    display("BIG THIEF AUTO: PREPARE TO DIEEEEEEEEEEEE")

    combat(gameState, [enemy_dict["boss"]["legendary"]])

    display("BIG THIEF AUTO: NOOOOOOOOOOOOOOOO")
    display("BIG THIEF AUTO: I HAVE BEEN VAINQUISHED")
    display("*dies*")
    display("...")
    display("Well then, I guess you have reached the end.")
    
    return res