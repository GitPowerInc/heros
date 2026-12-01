from OUTILS.display import display
from random import randint, random, sample
from time import *

def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    display("=== CRÉATION DU PERSONNAGE ===")
    display("Greetings, adventurer. What may your name be? ")
    name: str = input()
    classe: list = ["Knight", "Wizard", "Archer"]
    gameState: dict = {
        "name": name,
        "classe": "",
        "level": 1,
        "XP": 0,
        "phyStrength": 1,
        "magicStrength": 1, #multiplicator of each spell
        "phyDefense": 1,
        "magicDefense": 1,
        "stamina": 0,
        "maxStamina": 0,
        "mana": 0,
        "maxMana": 0,
        "health": 1,
        "maxHealth": 1,
        "inventory": [],
        "maxStorage": 3,
        "gold": 0,
        #"carte":creer_carte(),
        "position":(0,1,1)
    }

    display("Choisissez votre classe : ")
    display("1 - Mage   2 - Chevalier   3 - Archer")
    choixPossibles: list = ["1","2","3"]
    choix: int = "-1"
    while choix not in choixPossibles:
        choix = input("> ")
        if choix == "1":
            gameState["inventory"].append("Wooden Sword")
            gameState["strength"] = 7
            gameState["HP"] = 20
            gameState["stamina"] = 10
            gameState["maxStamina"] = 10

        elif choix == "2":
            gameState["inventory"].append("Wooden Stick")
            gameState["strength"] = 10
            gameState["HP"] = 12
            gameState["mana"]=10
            gameState["maxMana"]=10

        elif choix == "3":
            gameState["inventory"].append("Wooden Bow")
            gameState["strength"] = 7
            gameState["HP"] = 20
            gameState["mana"]=6
            gameState["maxMana"]=6
            gameState["stamina"] = 8
            gameState["maxStamina"] = 8

        else:
            display("Choix invalide.")

    gameState["classe"] = classe[int(choix)-1]

    display(f"Bienvenue dans le donjon, honorable {gameState['classe']} ! Voici vos stats :")
    for name, val in list(gameState.items())[2:]:
        display(f"\t- {name.capitalize()}: {val}")
    return gameState
