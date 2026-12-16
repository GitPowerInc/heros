from OUTILS.display import display, getChoices

def page15(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("You enter in a room where there are 2 doors:")
    display("The first one is similar to the other ones you encountered so far.")
    display("The second one seems to be locked, and too solid to be broken.")
    display("But with the right key, you should be able to open it.")
    
    i=getChoices(["Try to open the locked door","Continue passing the usual door"],["You try to open the locked door","You enter in the next room"])

    if i==1:
        res=17
    elif i==0:
        if "Silver Key" in gameState["consumables"]["other"]:
            display("You open the door with your silver key. As you unlock the door, you feel the key in your hand slip through your hands.")
            display("As soon as it touches the ground, it becomes absorbed by some kind of blackhole or something.")
            display("Who cares though, you've already opened the door.")
            gameState["consumables"]["other"].pop("Silver Key")
            res=16
        else:
            display("You don't have the right key, you can't open the door.")
            display("You continue in the other room.")
            res=17

    return res