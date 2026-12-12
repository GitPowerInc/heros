from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page18(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("As you near the end of the first floor, you sense an ominous feeling of danger incoming.")
    display("Your instincts turned out to be right. The earth starts trembling; the Corrupted Knight is here. It emanates a glowing red.")
    combat(gameState, [enemy_dict["knight"]["common"]])
    
    res = 18

    return res