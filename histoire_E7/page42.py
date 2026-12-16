from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page42(gameState: dict) -> int:
    res: int = 43                  # par défaut : cas non prévu
    enemyList = [enemy_dict["pirate"]["epic"].copy()]

    display("???: WHAT, you made it through MY ninjas?? How dare you!")
    display("???: Have a go at this one, bet ya can't get past that MUAHAHAHA")

    if gameState["firstLoop"]:
        display("Progress: 8/9")
    else:
        display("Progress: 8/8")
    
    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        res = 43
        if gameState["class"]=="wizard":
            gameState["unlockedAttacks"].append("Fireball")
        elif gameState["class"]=="knight":
            gameState["unlockedAttacks"].append("Recursive Chainsaw")
        else:
            gameState["unlockedAttacks"].append("Arcane Bolt")
        display("WWOOWOWOOWOW, you unlocked a multi-turn attack!")
    elif not hasWon:
        res=-1

    return res
