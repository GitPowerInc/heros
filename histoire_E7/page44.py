from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page44(gameState: dict) -> int:
    res: int = 45                  # par défaut : cas non prévu
    enemyList = [enemy_dict["undead"]["epic"].copy(), enemy_dict["undead"]["epic"].copy()]

    display("???: You are getting closer...")

    if gameState["firstLoop"]:
        display("Progress: 7/9")
    else:
        display("Progress: 7/8")

    hasWon:bool = combat(gameState, enemyList) #add effect system
    if hasWon:
        res = 45
    elif not hasWon:
        res=-1

    return res
