from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page39(gameState: dict) -> int:
    res: int = 40                  # par défaut : cas non prévu
    enemyList = [enemy_dict["zombie"]["rare"].copy(), enemy_dict["zombie"]["rare"].copy(), enemy_dict["jellycube"]["rare"].copy()]

    if gameState["firstLoop"]:
        display("Progress: 3/9")
    else:
        display("Progress: 3/8")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 40
    elif not hasWon:
        res=-1

    return res
