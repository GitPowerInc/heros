from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page27(gameState: dict) -> int:
    res: int = 28                  # par défaut : cas non prévu
    enemyList = [enemy_dict["witch"]["rare"].copy()]

    display("You continue advancing, blablabla... Oh no, a witch!")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        display("Not bad, at this rate you might even be able to complete the game.")
    elif not hasWon:
        res=-1

    return res
