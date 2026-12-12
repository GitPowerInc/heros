from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page47(gameState: dict) -> int:
    res: int = 48                  # par défaut : cas non prévu

    display("???: Well, that's awkard. A shop was supposed to be here, but it looks like you have been catfished.")
    display("???: Here, take these so I won't kill you right away.")

    gameState["Inventory"].append("Mighty Armor") #add Bulletproof vest
    display("You have found a Mighty Armor!")
    
    gameState["unlockedAttacks"].append("Super-Duper Mega Attack")
    display("You have unlocked Super-Duper Mega attack!")

    gameState["Inventory"].append("Lucky Sword") #add Bulletproof vest
    display("You have found a Lucky Sword!")
    
    return res