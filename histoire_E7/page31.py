from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page31(gameState: dict) -> int:
    res: int = 31                  # par défaut : cas non prévu

    display("You are now faced with 3 skeletons.")

    combat(gameState, [enemy_dict["skeleton"]["rare"]]*3)

    display(f"You have gained 50 gold. You now have {gameState["gold"]}.")
    
    return res