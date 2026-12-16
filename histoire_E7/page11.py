from OUTILS.display import *
from OUTILS.shop import *

def page11(gameState: dict) -> int:
    res: int = 12

    shop(gameState,0)
    
    if "Silver Key" in gameState["consumables"]["other"]:
        display("Joe: Ah, and since you've bought my favorite item, let me give you a special treat. Take it, you might need it soon!")
        display("You got Dev Gods Health Potion!")
        display("You placed Dev Gods Health Potion in your bag.")
        gameState["consumables"]["potion"]["Dev Gods Health Potion"]=1
    display("Joe: Alrighty, cya later aligater!")
    
    return res
    