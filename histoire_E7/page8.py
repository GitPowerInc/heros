def page4(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    print("You are now faced with a dilemma: two paths stand before you. Which one will you pick?")
    input("")
    print("1 - Left   2 - Right")
    choice: str = input("> ")

    if choice==1:
        print("You decide to turn left. Good luck!")
        res = 5
    elif choice==2:
        print("You decide to turn right. Good luck!")
    else:
        print("Invalid choice.")
        res = 8                  # on reste sur cette page

    return res