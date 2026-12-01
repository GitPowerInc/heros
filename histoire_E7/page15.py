def page15(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    print("You enter in a room where there are 2 doors:")
    print("The first one is like similar to the other ones you encountered so far.")
    print("The second one seems to be locked, and too solid to be broken.")
    print("But with the right key, you should be able to open it.")
    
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