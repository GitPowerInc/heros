from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page31(gameState: dict) -> int:
    res: int = 32                  # par défaut : cas non prévu
    enemyList = [enemy_dict["skeleton"]["rare"].copy(), enemy_dict["skeleton"]["rare"].copy(), enemy_dict["skeleton"]["rare"].copy()]

    display("You are now faced with 3 skeletons.")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 32
    elif not hasWon:
        res=-1

    return res
