from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page17(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("You advance through the intricate intricacies of the gloomy corricors.")
    display("You see 3 smol looking zombies approaching you!")
    combat(gameState, [enemy_dict["zombie"]["common"], enemy_dict["zombie"]["common"], enemy_dict["zombie"]["common"]])
    
    res = 18

    return res