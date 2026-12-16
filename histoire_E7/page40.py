from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page40(gameState: dict) -> int:
    res: int = 41                  # par défaut : cas non prévu
    enemyList = [enemy_dict["skeleton"]["medium-rare"].copy(), enemy_dict["skeleton"]["medium-rare"].copy()]

    if gameState["firstLoop"]:
        display("Progress: 4/9")
    else:
        display("Progress: 4/8")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 41
    elif not hasWon:
        res=-1

    return res
