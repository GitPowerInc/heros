from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page46(gameState: dict) -> int: #add gamestate flag that checks if has already enetered the loop
    res: int = 37                  # par défaut : cas non prévu
    enemyList = [enemy_dict["knight"]["epic"].copy()]

    display("???: Oh well. Looks like you've reached the final step. You might have met my personal assistant before.")
    display("???: But beware, I might have... AMPLIFIED him a bit. MUAHAHAHAAHA")


    display("[BOSS ALERT] Progress: 9/9")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        display("Well, at least that's what you thought... until it magically vanishes from your view, fleeing from his boss, fleeing from this world.")
        gameState["firstLoop"]=False
        #ascii_knight()
    elif not hasWon:
        res=-1

    return res
