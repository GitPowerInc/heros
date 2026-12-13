from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *


def page13(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("You stepped on the plant. A growl escaped from its insides.")
    combat(gameState, [enemy_dict["weak_plant"]["uncommon"]])
    
    res = 15

    return res