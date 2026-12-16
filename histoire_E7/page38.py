from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page38(gameState: dict) -> int:
    res: int = 39                  # par défaut : cas non prévu
    enemyList = [enemy_dict["jellycube"]["rare"].copy(), enemy_dict["jellycube"]["rare"].copy(), enemy_dict["jellycube"]["rare"].copy()]

    display("Welcome to the dungeon. You will have to survive through a total of 9 fights.")
    display("???: Let's start with some slimes, shall we? Show me what you've got.")

    if gameState["firstLoop"]:
        display("Progress: 2/9")
    else:
        display("Progress: 2/8")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 39
    elif not hasWon:
        res=-1

    return res
