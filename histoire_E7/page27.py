from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page27(gameState: dict) -> int:
    res: int = 28                  # par défaut : cas non prévu

    display("You continue advancing, blablabla... Oh no, a witch!")
    combat(gameState, [enemy_dict["witch"]["rare"]])

    display("Not bad, at this rate you might even be able to complete the game.")
    
    return res