from OUTILS.display import *

def page4(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("Dungeon Master: You are now all set to begin your adventure. Are you ready?")
    choice: str = getAnswer("1 - Yep!   2 - Uh, I'm not sure...")

    if choice=="1" or choice=="2":
        print("Alright then. Bye bye!")
        res = 5
    else:
        print("Invalid choice.")
        res = 4                  # on reste sur cette page

    return res