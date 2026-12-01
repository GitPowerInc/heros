def page5(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    #ascii art (dungeon door closes)

    if choice=="1" or choice=="2":
        print("Alright then. Bye bye!")
        res = 6
    else:
        print("Invalid choice.")
        res = 5                  # on reste sur cette page

    return res