from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page41(gameState: dict) -> int:
    res: int = 42                  # par défaut : cas non prévu
    enemyList = [enemy_dict["ninja"]["epic"].copy(), enemy_dict["ninja"]["epic"].copy()]

    display("???: Okay, I see you've learnt how to fight. Let's step it up a notch, hahah!")

    if gameState["firstLoop"]:
        display("Progress: 4/9")
    else:
        display("Progress: 4/8")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 42
    elif not hasWon:
        res=-1

    return res
