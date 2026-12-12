from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page30(gameState: dict) -> int:
    res: int = 31                  # par défaut : cas non prévu

    display("You open the left door.")
    display("Wow, a golden goblin!")

    combat(gameState, [enemy_dict["goblin"]["rare"]])

    display(f"You have gained 50 gold. You now have {gameState["gold"]}.")
    
    return res