from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page42(gameState: dict) -> int:
    res: int = 43               # par défaut : cas non prévu

    display("???: WHAT, you made it through MY ninjas?? How dare you!")
    display("???: Have a go at this one, bet ya can't get past that MUAHAHAHA")

    display("Progress: 5/9")
    combat(gameState, [enemy_dict["pirate"]["epic"]])
    
    return res