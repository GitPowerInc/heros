from OUTILS.display import *

def page11(gameState: dict) -> int:
    res: int = 0

    display("John: The shop is still in construction. It is not ready yet. Come back later.")
    display("John: By the way, it's a good news that you managed to come here! The code works fine.")
    display("John: I hope you like the game for the moment, even though it's still a draft.")
    display("John: In the meantime, you can try this function where you have to enter a number:")

    choix = input("...\n>")
    if choix.isdigit():
        display("Uhhh, good for you I guess")
        res=12
    else:
        print("tu sais pas lire ou quoi?")
        res=-1
    
    display("John: Ah and I almost forgot. Drink this, your health is kinda low rn.")
    display("You drink Health Potion!")
    display("Your health is now fully restored.")
    gameState["health"]=gameState["maxHealth"]
    display("Alrighty, cya later aligater!")
    
    return res
    