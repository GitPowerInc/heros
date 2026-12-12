from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page10(gameState: dict) -> int:
    res: int = -2
    enemyList = [enemy_dict["skeleton"]["common"].copy()]

    display("You enter the next room and see a baby skeleton. Both you and the skeleton immediately prepare to fight.")
    
    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        display("You won your first \"real\" fight!")
        res = 11
    elif not hasWon:
        res=-1

    return res