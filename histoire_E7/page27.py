from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page27(gameState: dict) -> int:
    res: int = 28                  # par défaut : cas non prévu

    display("You continue advancing, blablabla... Oh no, a witch!")
    combat(gameState, [enemy_dict["witch"]["rare"]])

    display("Good stuff, you seem to get better at this.")
    
    return res