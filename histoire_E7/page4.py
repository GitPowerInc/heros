from OUTILS.display import * 

def page4(gameState: dict) -> int: #pages are pretty self-explanatory.
    res: int = -2                  # par défaut : cas non prévu

    display("Dungeon Master: You are now all set to begin your adventure. Are you ready?")
    choice:int = getChoices(["Yep!", "Uh, I'm not sure..."], ["",""])

    if choice==0 or choice==1:
        display("Alright then. Bye bye!")
        res = 5

    return res