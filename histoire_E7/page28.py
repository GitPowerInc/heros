from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *
from ASCII.ascii_slop import ascii_slop

def page28(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    getAnswer("You reach a new door. Press any key to open it.")

    ascii_slop() #this looks absolutely disgusting, name checks out
    
    display("Would you like to stay in the room for a bit longer, or leave now?")
    i=getChoices(["Stay, of course. Loving the AI slop today.","I'm outta here."],["",""])

    if i==0:
        display("Looks like you've entered a loop!")
        res = 28
    elif i==1:
        display("Sane choice.")
        display("Now, how about some gambling?")
        j=getChoices(["Gimme some of that, please and thank you.","Meh, I'd rather pass."],["Of course. Here are two doors: Left or Right?","..."])
        if j==0:
            k=getChoices(["Left.","Right."],["Ohohoho, look who just got lucky!","HAHA, you lost."])
            if k==0:
                res=30
            else:
                res=29
        else:
            res=31


    else:
        display("Warning: unexpected choice value at page 28.")
        res=31
    
    return res