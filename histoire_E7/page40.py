from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page40(gameState: dict) -> int:
    res: int = 41               # par défaut : cas non prévu

    display("Progress: 3/9")
    combat(gameState, [enemy_dict["skeleton"]["medium-rare"]]*2)
    
    return res