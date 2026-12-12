from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page44(gameState: dict) -> int:
    res: int = 45               # par défaut : cas non prévu

    display("???: You are getting closer...")

    display("Progress: 7/9")
    combat(gameState, [enemy_dict["undead"]["epic"]]*2) #add effect system
    
    return res