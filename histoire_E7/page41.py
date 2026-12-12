from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page40(gameState: dict) -> int:
    res: int = 41               # par défaut : cas non prévu

    display("???: Okay, I see you've learnt how to fight. Let's step it up a notch, hahah!")

    display("Progress: 4/9")
    combat(gameState, [enemy_dict["ninja"]["epic"]]*2)
    
    return res