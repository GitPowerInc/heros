from OUTILS.display import *

def page24(gameState: dict) -> int:
    res: int = 24                  # par défaut : cas non prévu

    display("At last, it seems you have both reached a dead end. The shadow is now cornered, what will you do?")
    i=getChoices(["Fight it. THERE CAN ONLY BE ONE!","Approach it slowly. Who knows, maybe the poor creature just lost its way?"],["A fight it is, then.","Ouhhh, daring today, are we?"])

    if i==0:
        display("...")
        res=26
    elif i==1:
            res=25

    return res