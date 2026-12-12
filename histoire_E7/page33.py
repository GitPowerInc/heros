from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page33(gameState: dict) -> int:
    res: int = 34                  # par défaut : cas non prévu

    display("You encounter a wild bear. Oh man, what is it even doing here?")

    combat(gameState, [enemy_dict["bear"]["rare"]])
    
    return res