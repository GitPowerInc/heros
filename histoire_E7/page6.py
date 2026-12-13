from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat


def page6(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    print("A Jelly cube is blocking the way. It cannot attack, but it will provide you with useful food.")
    
    combat(gameState, [enemy_dict["jellycube"]["common"]])
    print("After gathering that useful food, you continue.")
    
    res = 7

    return res

    #to do later: rename to 101 (change naming convention floor 1 stage 01 = 101)