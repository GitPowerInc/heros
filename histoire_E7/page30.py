from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page30(gameState: dict) -> int:
    res: int = 31                  # par défaut : cas non prévu
    enemyList = [enemy_dict["goblin"]["rare"].copy()]

    display("You open the left door.")
    display("Wow, a golden goblin!")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        display(f"You have gained 50 gold. You now have {gameState["gold"]}.")
    elif not hasWon:
        res=-1

    return res
