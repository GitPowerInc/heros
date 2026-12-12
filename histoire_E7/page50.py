from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page50(gameState: dict) -> int:
    res: int = 51                 # par défaut : cas non prévu

    getAnswer("What a great day, you stumbled upon a chest! Press any key to open.")

    gameState["Inventory"].append("Lucky Sword") #add Bulletproof vest
    display("You have found a Lucky Sword!")
    
    return res