def page7(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("As you advance through the cave, you stumble upon a small-looking chest.")
    printText("Press any key to open.")
    input(">")

    if gameState["class"]=="archer":
        gameState["inventory"].append("Wooden Sword")
        res = 7
    elif choice=="2":
        print("When you stomp on the plant, it starts moving and tries to attack you.")
        res = 13
    else:
        print("Invalid choice.")

    return res