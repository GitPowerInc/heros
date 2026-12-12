from OUTILS.display import *
from OUTILS.shop import *

def page11(gameState: dict) -> int:
    res: int = 12

    shop(gameState,0)
    
    display("John: Ah and I almost forgot. Drink this, your health is kinda low rn.")
    display("You drink Health Potion!")
    display("Your health is now fully restored.")
    gameState["health"]=gameState["maxHealth"]
    display("Alrighty, cya later aligater!")
    
    return res
    