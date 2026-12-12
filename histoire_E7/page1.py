from OUTILS.display import *

def page1(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("As you walk towards your first dungeon, you find a hooded figure next to the entrance, staring at you.")
    display("Dungeon Master: " + gameState["name"] + ", is it?")
    display("Dungeon Master: " + gameState["class"] + ", level " + str(gameState["level"]) + ".")
    display(f"You have {gameState["health"]} health and {gameState["maxStorage"]} inventory slots.")
    display("Dungeon Master: the cave door is behind me.")
    display("Dungeon Master: are you new here? (Press Enter to show options.)")
    choice:str=getAnswer("1 - Yep!   2 - Nah, let me cook")
#fix so it doesn't give money over and over again if invalid choice
    if choice=="1":
        display("Dungeon Master: I'm sure you'll be fine. There's a Jelly Cube a few steps eastward, so you'll be able to test yourself there anyway.")
        res = 4
    elif choice=="2":
        display("Dungeon Master: your funeral. Or theirs.")
        res = 4
    else:
        display("Invalid choice.")
        res = 1                  # on reste sur cette page

    # gives money only if user skips the tutorial (else, will be given after)
    if res==2 or res==4:
        gameState["gold"] += 10
        display("Dungeon Master: here, take these with you. They might be helpful in the future.")
        display(f"You now have {gameState["gold"]} gold.")

    return res