def page1(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    print("As you walk towards your first dungeon, you find a hooded figure next to the entrance, staring at you.")
    print("Dungeon Master: " + gameState["name"] + ", is it?")
    print("Dungeon Master: " + gameState["classe"] + ", level " + str(gameState["level"]) + ".")
    print("You have", gameState["health"], "health and", gameState["maxStorage"], "inventory slots.")
    print("Dungeon Master: the cave door is behind me. Ten gold for you, spend it well.")
    print("Dungeon Master: are you new here?")
    print("1 - Yep!   2 - Nah, let me cook")
    choice: str = input("> ")

    if choice=="1":
        print("Dungeon Master: then listen, it is only two pages.")
        res = 2
    elif choice=="2":
        print("Dungeon Master: your funeral. Or theirs.")
        res = 4
    else:
        print("Invalid choice.")
        res = 1                  # on reste sur cette page

    # gives money only if user skips the tutorial (else, will be given after)
    if res!=1:
        gameState["gold"] += 10
        print("Dungeon Master: ten gold, as promised. You now have", gameState["gold"], "gold.")

    return res