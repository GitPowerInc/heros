def page12(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    print("You enter in a corridor, but a 1 metre high flower is blocking it.")
    print("You think that if you pluck it, you would make quite a lot of money,")
    print("but you feel a dark energy emanating from it.")
    print("You hesitate between getting it and ignoring it to continue your adventure.")
    
    print("1 - Pluck it   2 - Stomp on it and continue")
    choice: str = input("> ")

    if choice=="1":
        print("The plant is attacking you!!")
        res = 14
    elif choice=="2":
        print("When you stomp on the plant, it starts moving and tries to attack you.")
        res = 13
    else:
        print("Invalid choice.")

    return res