def page4(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    print("Dungeon Master: You are now all set to begin your adventure. Are you ready?")
    input("")
    print("1 - Yep!   2 - Uh, I'm not sure...")
    choice: str = input("> ")

    if choice=="1" or choice=="2":
        print("Alright then. Bye bye!")
        res = 5
    else:
        print("Invalid choice.")
        res = 4                  # on reste sur cette page

    return res