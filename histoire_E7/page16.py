from OUTILS.display import *

def page16(gameState: dict) -> int:
    res: int = 17                  # par défaut : cas non prévu

    display("As you enter the room, you find a big, silver chest waiting for you.")
    null:str=getAnswer("Press any key to open.")

    gameState["gold"]+=50
    gameState["inventory"].append("Silver Armor")
    
    display(f"You found 50 coins. You now have {gameState["gold"]} gold.")
    display(f"You found a Silver Armor! Your current inventory looks like this: {gameState["inventory"]}")


    return res