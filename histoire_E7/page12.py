from OUTILS.display import *

def page12(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("You enter in a corridor, but a 1 metre high flower is blocking it.")
    display("You think that if you pluck it, you would make quite a lot of money reselling it, but you feel a dark energy emanating from it.")
    display("You hesitate between getting it and ignoring it to continue your adventure.")
    
    choice:int = getChoices(["Pluck it","Stomp on it and continue"],["The plant is attacking you!!","When you stomp on the plant, it starts moving and tries to attack you."])

    if choice==0:
        res = 14
    elif choice==1:
        res = 13
    else:
        display("Warning: unexpected choice value at page 12.")

    return res