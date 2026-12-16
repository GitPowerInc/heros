from OUTILS.display import *

def page7(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("As you advance through the cave, you stumble upon a small-looking chest.")
    display("Press any key to open.")

    if gameState["class"]=="knight":
        gameState["inventory"].append("Wooden Sword")
        gameState["unlockedAttacks"] = ["Sword Attack"]
        res = 8
    elif gameState["class"]=="wizard":
        gameState["inventory"].append("Wooden Stick")
        gameState["unlockedAttacks"] = ["Stick Attack"]
        res = 8
    elif gameState["class"]=="archer":
        gameState["inventory"].append("Wooden Bow")
        gameState["unlockedAttacks"] = ["Bow Attack"]
        res = 8
    else:
        display("Uhm, who the fuck are you?")

    display(f"Hurray, you have found a {gameState["inventory"][0]}!")



    return res