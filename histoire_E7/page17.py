from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page17(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu
    enemyList = [enemy_dict["zombie"]["common"].copy(), enemy_dict["zombie"]["common"].copy(), enemy_dict["zombie"]["common"].copy()]

    display("You advance through the intricate intricacies of the gloomy corricors.")
    display("You see 3 smol looking zombies approaching you!")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 18
    elif not hasWon:
        res=-1

    return res
