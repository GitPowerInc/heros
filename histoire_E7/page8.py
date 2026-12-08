from OUTILS.display import *

def page8(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    print("You are now faced with a dilemma: two paths stand before you. Which one will you pick?")

    choice:int=getChoices(["Left","Right"],["You decide to turn left.","You decide to turn right."])

    if choice == "1":
        res = 9
    elif choice == "2":
        res = 10
    else:
        print("Invalid choice.")
        res = 8                  # on reste sur cette page

    return res