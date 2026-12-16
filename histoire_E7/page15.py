from OUTILS.display import display, getChoices

def page15(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("You enter in a room where there are 2 doors:")
    display("The first one is like similar to the other ones you encountered so far.")
    display("The second one seems to be locked, and too solid to be broken.")
    display("But with the right key, you should be able to open it.")
    
    i=getChoices(["Continue passing the usual door","Try to open the locked door"],["You enter in the next room","You try to open the locked door"])

    if i==0:
        res=17
    elif i==1:
        if "Silver Key" in gameState["consumables"]["other"]:
            display("You open the door with your silver key.")
            res=16
        else:
            display("You don't have the right key, you can't open the door.")
            display("You continue in the other room.")
            res=17

    return res