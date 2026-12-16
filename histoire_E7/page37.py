from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page37(gameState: dict) -> int:
    res: int = 37               # par défaut : cas non prévu

    display("You find yourself in a huge room with many paths. One of them looks sinister, and another one needs a special key. Which one will you choose?")
    i=getChoices(["Go back to shop","Carry on and go down the rabbit-hole of a mini-dungeon", "Advance towards the locked door"],["","???: Have fun, or not.","..."])


    if i==2:
        if "Dungeon Key" in gameState["consumables"]["other"]:
            display("???: Okay fine, you can leave now. But don't forget: once in the loop, always in the loop!")
            getAnswer("Press any key to open the door.")
            display("...............")
            res=47
        else: 
            display("???: What are you looking at? I told you it was locked!")
            display("???: Into the loop you go, then.")
    elif i==0:
        res=36
    else:
        res=38
    return res