from OUTILS.display import *
from OUTILS.shop import *

def page20(gameState: dict) -> int:
    res: int = 21                 # par défaut : cas non prévu

    display(f"Dungeon Master: Ah, {gameState["name"]}, you're still alive!")
    getChoices(["Well, duh","Right..."],["",""])
    display("Dungeon Master: That's good. In any case, welcome to Floor 2. Here, you'll encounter much stronger monsters.")
    display("Dungeon Master: I advise you to take a look at what the shop has to offer, as you'll probably need some new equipment.")
    display("Dungeon Master: Any questions before I leave?")
    getChoices(["I'm quite alright, thank you.", "Actually, there's something I wanted to ask"],["Great. Not like I would've listen anyways. See ya!","Well, that's too bad. Gotta go, bye!"])


    #spawn shop number 2 (index 1)
    shop(gameState,1)

    return res