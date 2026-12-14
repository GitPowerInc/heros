from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page29(gameState: dict) -> int:
    res: int = 31                  # par défaut : cas non prévu

    gameState["health"]//=2
    display("You lose 50% of your HP. You are still able to reach the corridor beyond, though.")
    
    return res