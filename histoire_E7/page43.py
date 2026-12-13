from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page43(gameState: dict) -> int:
    res: int = 44               # par défaut : cas non prévu

    display("???: I fear I may have underestimated you.")

    display("Progress: 6/9 (nice)")
    combat(gameState, [enemy_dict["ghost"]["epic"]]*2)
    
    return res