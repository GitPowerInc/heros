from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page48(gameState: dict) -> int:
    res: int = 49                 # par défaut : cas non prévu

    getAnswer("Try to test your newfound attacks on this guy over there.")

    combat(gameState, [enemy_dict["dummy"]["rare"]])

    
    return res