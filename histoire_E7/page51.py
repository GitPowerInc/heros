from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page51(gameState: dict) -> int:
    res: int = 52                  # par défaut : cas non prévu
    enemyList = [enemy_dict["boss"]["legendary"].copy()]

    display("Hurray, you finally see the end of the floor!")
    display(".............................................")
    display("???: YOU THOUGHT THIS WAS OVER, DID YOU?!")
    display("???: WELL, YOU WILL HAVE TO GET THROUGH ME FIRST, MUAHAHAHAHAHHAHAHAHAHAAHAHAHHAHAHHAHAHHAHAHAHAHHAAAA")
    display("The earth starts trembling...")

    display("A massive figures surges in.")
    display("BIG THIEF AUTO: PREPARE TO DIEEEEEEEEEEEE")

    if gameState["hasSpared"]==True:
        gameState["ally"]=enemy_dict["knight"]["epic"].copy()
        display("...")
        display("BIG THIEF AUTO: WHAT!?")
        display("BIG THIEF AUTO: WHAT ARE YOU DOING HERE, MY LOYAL KNIGHT??")
        display("BIG THIEF AUTO: HOW DARE YOU TURN AGAINST ME, THE DESTROYER OF THE WORLDS")
        display("BIG THIEF AUTO: WELL TOO BAD FOR YOU. YOU WILL HAVE TO PAY THE PRICE, MUAHAHAHAHHAAHAHH")
        enemyList[0]["health"]==900
        enemyList[0]["maxHealth"]==900
        enemyList[0]["phyStrength"]==50
        enemyList[0]["magicStrength"]==50



    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        display("BIG THIEF AUTO: NOOOOOOOOOOOOOOOO")
        display("BIG THIEF AUTO: I HAVE BEEN VAINQUISHED")
        display("*dies*")
        display("...")
        display("Well then, I guess you have reached the end.")
    elif not hasWon:
        res=-1

    return res
