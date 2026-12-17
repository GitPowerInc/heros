from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *
from OUTILS.shop import shop

def page36(gameState: dict) -> int:
    res: int = 37                  # par défaut : cas non prévu

    display("???: Well, that's awkard. A shop was supposed to be here, but it looks like you have been catfished.")
    display("???: Here, take these so you don't die right away.")

    if gameState["class"]=="knight" and "Flamethrower" not in gameState["unlockedAttacks"]:
        gameState["magicStrength"]+=20
        gameState["magicDefense"]+=20
        gameState["unlockedAttacks"].append("Flamethrower")
        display("You have unlocked magic attacks!")
    elif gameState["class"]=="wizard" and "Mighty Punch" not in gameState["unlockedAttacks"]:
        gameState["phyStrength"]+=20        
        gameState["phyDefense"]+=20 
        gameState["unlockedAttacks"].append("Mighty Punch")
        display("You have unlocked physical attacks!")
    elif gameState["class"]=="archer" and "Mighty Punch" not in gameState["unlockedAttacks"]:
        gameState["phyStrength"]+=15
        gameState["phyDefense"]+=15
        gameState["magicStrength"]+=12
        gameState["magicDefense"]+=12        
        gameState["unlockedAttacks"].append("Mighty Punch")
        display("You have unlocked a special attack!")
    
    display("???: Just kidding. It's actually here, I just wanted to give you a bit of free stuff so you don't just die right away.")
    shop(gameState,2)

    return res