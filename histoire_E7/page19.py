from OUTILS.display import *

def page19(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    print("The Corrupted Knight seems to be hors de combat. Do you want to spare him, or slay him and ensure he will not come back?")
    input("")
    print("1 - End   2 - Spare")
    choice: str = input("> ")

    if choice=="1":
        print("You throw your weapon at him. A pool emerges as you leave him.")
        #set flag endedKnight to true 
        gameState["hasSpared"]=True
        res = 20
    elif choice=="2":
        print("You decide to leave him as is. He has already endured enough as it is.")
        #set flag endedKnight to false 
        res = 20
    else:
        print("Invalid choice.")
        res = 19                  # on reste sur cette page

    display("Bravo, you have reached the end of floor 1! Press any key to continue:")

    #print transition from floor one to 2 animation (perhaps going down some escalators with a torch, reusable for the next one)

    return res