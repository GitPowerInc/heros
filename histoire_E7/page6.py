from OUTILS.enemy import enemy_dict
from OUTILS.combat import *


def page6(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    print("A Jelly cube is blocking the way. It cannot attack, but it will provide you with useful food.")
    
    rows: list = ["heheeheheh", "hohohoohhohohoo"]
    for row in getBox(rows,4,6):
        print("|" + row + "|")

    combat(gameState, [enemy_dict["jellycube"]["common"]])
    print("After gathering that useful food, you continue.")
    
    res = 7

    return res