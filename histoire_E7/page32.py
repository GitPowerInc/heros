from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page32(gameState: dict) -> int:
    res: int = 33                  # par défaut : cas non prévu

    display("Quite the long walk today, innit?")
    display("You have found a health potion! What would you like to do?")
    i=getChoices(["Drink now.","Store and use later."],["You drink the potion.","You place the potion inside your bag."])

    if i==0:
        gameState["health"]=gameState["maxHealth"]
        display("Your health has been fully restored.")
    else:
        if "health_potion" in gameState["consumables"]["potions"].keys():
            gameState["consumables"]["potions"]+=1
        else:
            gameState["consumables"]["potions"]=1
        
            
    return res