from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page45(gameState: dict) -> int:
    res: int = 46               # par défaut : cas non prévu

    display("???: You are getting closer...")

    display("Progress: 8/9")
    combat(gameState, [enemy_dict["jellyCube"]["rare"]]*5)
    
    return res