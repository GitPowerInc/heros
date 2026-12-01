def page7(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("As you advance through the cave, you stumble upon a small-looking chest.")
    printText("Press X to open.")
    input(">")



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