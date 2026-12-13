from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page33(gameState: dict) -> int:
    res: int = 34                  # par défaut : cas non prévu
    enemyList = [enemy_dict["bear"]["rare"].copy()]

    display("You encounter a wild bear. Oh man, what is it even doing here?")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 34
    elif not hasWon:
        res=-1

    return res
