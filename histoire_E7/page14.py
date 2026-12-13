from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page14(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu
    enemyList = [enemy_dict["plant"]["uncommon"].copy()]

    display("You try to collect the plant. Unfortunately for you, it bites! MUAHAHAHHAHAH")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 15
    elif not hasWon:
        res=-1

    return res
