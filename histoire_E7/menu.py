from OUTILS.display import *
from random import randint, random, sample
from time import *
from OUTILS.progressBar import showBars
from ASCII.ascii_heroes import character

def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    display("Press enter to start the game.")
    printText("=== CHARACTER CREATION ===\n")
    sleep(30*speed)
    name:str = ""
    while name == "":
        name = getAnswer("Greetings, adventurer. What may your name be?")
        if name == "":
            display("Please enter a name that is not blank.")
    classe: list = ["Knight", "Wizard", "Archer"]
    gameState: dict = {
        "name": name,
        "class": "",
        "lastHit": 0,
        "lastMissed": False,
        "maxHealth": 1,
        "maxStamina": 0,
        "maxMana": 0,
        "consumables": {"potion":dict(),"scroll":dict(), "enemy drop":dict(), "other":dict()},
        "maxStorage": 3,
        "level": 1,
        "XP": 0,
        "health": 1,
        "stamina": 0,
        "mana": 0,
        "equipped": {"weapon":None, "armor":None,"amulet":None},
        "ally": None,
        "hasSpared": False,
        "phyStrength": 1,
        "magicStrength": 1, #multiplicator of each spell
        "phyDefense": 0,
        "magicDefense": 0,
        "dodge":0.05,
        "gold": 0,
        "inventory": [],
        "unlockedAttacks": ["Cute Punch"]
    }

    printText("Pick your class : ")
    sleep(20*speed)
    printText("1 - Knight   2 - Wizard   3 - Archer")
    sleep(20*speed)
    choixPossibles: list = ["1","2","3"]
    choix: int = "-1"
    while choix not in choixPossibles:
        choix = input("\n> ")
        if choix == "1":
            gameState["phyStrength"] = 7
            gameState["health"] = 20
            gameState["stamina"] = 10
            gameState["mana"]=7
            gameState["maxMana"]=7
            gameState["maxStamina"] = 10
            gameState["class"] = "knight"

        elif choix == "2":
            gameState["magicStrength"] = 10
            gameState["health"] = 12
            gameState["mana"]=10
            gameState["maxMana"]=10
            gameState["stamina"] = 7
            gameState["maxStamina"] = 7
            gameState["class"] = "wizard"


        elif choix == "3":
            gameState["phyStrength"] = 7
            gameState["health"] = 18
            gameState["mana"]=6
            gameState["maxMana"]=6
            gameState["manaRegen"] = 1
            gameState["stamina"] = 8
            gameState["maxStamina"] = 8
            gameState["staminaRegen"] = 1
            gameState["class"] = "archer"

        else:
            display("Invalid choice.")

    gameState["maxHealth"] = gameState["health"]
    #gameState["class"] = class[int(choix)-1]

    display(f"Welcome to the dungeon, honorable {gameState['class'].capitalize()}! Here are your stats :") #add ascii and showBars maybe with a full on cool scene when you discover your player
    for name, val in list(gameState.items())[16:]: #prints whatever shit you find in gameState LMAO
        display(f"\t- {name.capitalize()}: {val}")
    character(gameState)
    showBars(gameState,0,False)
    return gameState
