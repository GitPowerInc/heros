from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page39(gameState: dict) -> int:
    res: int = 40               # par défaut : cas non prévu

    display("Progress: 2/9")
    combat(gameState, [enemy_dict["zombie"]["rare"]]*2 + enemy_dict["jellycube"]["rare"])
    
    return res