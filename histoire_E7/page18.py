from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page18(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu
    enemyList = [enemy_dict["knight"]["rare"].copy()]

    display("As you near the end of the first floor, you sense an ominous feeling of danger incoming.")
    display("Your instincts turned out to be right. The earth starts trembling; the Corrupted Knight is here. It emanates a glowing red.")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 18
    elif not hasWon:
        res=-1

    return res
