from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page14(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("You try to collect the plant. Unfortunately for you, it bites! MUAHAHAHHAHAH")
    combat(gameState, [enemy_dict["plant"]["uncommon"]])
    
    res = 15

    return res