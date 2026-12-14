from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page48(gameState: dict) -> int:
    res: int = 49                  # par défaut : cas non prévu
    enemyList = [enemy_dict["dummy"]["rare"].copy()]

    getAnswer("Try to test your newfound attacks on this guy over there.")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 49
    elif not hasWon:
        res=-1

    return res
