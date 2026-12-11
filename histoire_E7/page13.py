from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat


def page13(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("You stepped on the plant. A growl escaped from its insides.")
    
    combat(gameState, [enemy_dict["jellycube"]["common"]])
    print("After gathering that useful food, you continue.")
    
    res = 7

    return res