from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page26(gameState: dict) -> int:
    res: int = 27                  # par défaut : cas non prévu

    display("Time to shine!")
    combat(gameState, [enemy_dict["shadow"]["legendary"]])

    display("Congratulations, you have angered the Dev Gods!")
    display("You are now cursed with Rabies.")

    gameState["maxHealth"]-=8
    gameState["health"]-=8

    return res