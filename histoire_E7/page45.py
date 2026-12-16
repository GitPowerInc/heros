from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page45(gameState: dict) -> int:
    res: int = 46                  # par défaut : cas non prévu
    enemyList = []
    display("???: You are getting closer...")

    if gameState["firstLoop"]:
        display("Progress: 8/9")
    else:
        display("Progress: 8/8")
        res=37

    for i in range(4):
        enemyList.append(enemy_dict["jellycube"]["rare"].copy())

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 46
    elif not hasWon:
        res=-1

    return res
