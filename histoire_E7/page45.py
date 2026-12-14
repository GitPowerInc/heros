from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page45(gameState: dict) -> int:
    res: int = 46                  # par défaut : cas non prévu
    enemyList = []

    display("???: You are getting closer...")

    display("Progress: 8/9")

    for i in range(5):
        enemyList.append(enemy_dict["jellycube"]["rare"].copy())

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 46
    elif not hasWon:
        res=-1

    return res
