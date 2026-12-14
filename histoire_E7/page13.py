from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page13(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu
    enemyList = [enemy_dict["weak_plant"]["uncommon"].copy()]

    display("You stepped on the plant. A growl escaped from its insides.")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 15
    elif not hasWon:
        res=-1

    return res
