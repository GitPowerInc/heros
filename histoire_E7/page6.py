from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page6(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu
    enemyList = [enemy_dict["jellycube"]["common"].copy()]

    display("A Jelly cube is blocking the way. It cannot attack, but it will provide you with useful food.")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        display("After gathering that useful food, you continue.")
        res = 7
    elif not hasWon:
        res=-1

    return res

    #to do later: rename to 101 (change naming convention floor 1 stage 01 = 101)
