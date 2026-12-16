from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page35(gameState: dict) -> int:
    res: int = 36                  # par défaut : cas non prévu
    enemyList = [enemy_dict["cloaker"]["rare"].copy()]

    display("It really is dark out here...")
    display("AH, A CLOAKER!!")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 36
    elif not hasWon:
        res=-1

    return res
