from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page43(gameState: dict) -> int:
    res: int = 44                  # par défaut : cas non prévu
    enemyList = [enemy_dict["ghost"]["epic"].copy(), enemy_dict["ghost"]["epic"].copy()]

    display("???: I fear I may have underestimated you.")

    if gameState["firstLoop"]:
        display("Progress: 6/9 (nice)")
    else:
        display("Progress: 6/8")
        
    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 44
    elif not hasWon:
        res=-1

    return res
