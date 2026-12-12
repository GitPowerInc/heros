from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page38(gameState: dict) -> int:
    res: int = 39               # par défaut : cas non prévu

    display("Welcome to the dungeon. You will have to survive through a total of 9 fights.")
    display("???: Let's start with some slimes, shall we? Show me what you've got.")

    display("Progress: 1/9")
    combat(gameState, [enemy_dict["jellycube"]["rare"]]*3)
    
    return res