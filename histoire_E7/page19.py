from OUTILS.display import *

def page19(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("The Corrupted Knight seems to be hors de combat. Do you want to spare him, or slay him and ensure he will not come back?")
    choice=getChoices(["End","Spare"],["You throw your weapon at him. A pool emerges as you leave him.","You decide to leave him. He has already endured enough as it is."])

    if choice==0:
        #set flag endedKnight to true 
        res = 20
    elif choice==1:
        #set flag endedKnight to false 
        gameState["hasSpared"]=True
        res = 20

    display("Bravo, you have reached the end of floor 1! Press any key to continue:")

    #print transition from floor one to 2 animation (perhaps going down some escalators with a torch, reusable for the next one)    
    return res