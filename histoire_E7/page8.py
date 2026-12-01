def page8(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    print("You are now faced with a dilemma: two paths stand before you. Which one will you pick?")
    input("")
    print("1 - Left   2 - Right")
    choice: str = input("> ")
    i=choices(["Continue passing the usual door","Try to open the locked door"],["You enter in the next room","You try to open the locked door"])
    if choice=="1":
        print("You decide to turn left.")
        res = 9
    elif choice=="2":
        print("You decide to turn right.")
        res = 9
    else:
        print("Invalid choice.")
        res = 8                  # on reste sur cette page

    return res