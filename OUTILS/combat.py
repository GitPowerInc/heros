from random import random
from OUTILS.item import items
from OUTILS.attack import attacks
from OUTILS.display import *

"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import combat_dragon
"""
#tour par tour
#multi-enemy

def single_damage(strength:int, defense:int, spell_atk:int)->int:
    """Calculates the damage dealt.

    Args:
        strength (int): The strengh of the player or enemy attacking.
        May be phyStrengh ou magicStrengh depending on the attack type.
        defense (int): The defense of the one attacked.
        spell_atk (int): The damage specific to the attack.

    Returns:
        int: The damage inflicted.
    """    
    dmg = spell_atk * strength * (10/(100+defense))
    res = round(dmg+0.2*dmg*random()-0.1)
    return res

print(single_damage(50,25,25))

def chooseAttack(gameState:dict)->str:
    res = None
    availableAttacks = []
    outputs = []
    for availableAttack in attacks[gameState["class"]].keys:
        if availableAttack in gameState["unlockedAttacks"]:
            availableAttacks += availableAttack
            outputs += "You chose" + availableAttack
        
        while res == None:
            printText("Choose an attack:")
            i = choices(availableAttacks,outputs)
            attack = attacks [gameState["class"]][availableAttack[i]]
            if attack["type"] == "phy":
                if cost > gameState["stamina"]:
                    printText("You cannot use this attack because you don't have enough stamina")
                else:
                    stamina -= attack["cost"]
                    res = attack["name"]
            elif attack["type"] == "magic":
                if cost > gameState["mana"]:
                    printText("You cannot use this attack because you don't have enough mana")
                else:
                    mana -= attack["cost"]
                    res = attack["name"]
    return res
                

        
    
#def multi_damage(): stamina

def player_turn(gameState: dict, enemies: list[dict])->None:
    """Manages one turn of a fight

    Args:
        gameState (dict): The game state
        enemies (list[dict]): The list of enemies
    """    
    attack = chooseAttack(gameState)
    single_damage(gameState, defense, spell_atk)
    
    

def combat(gameState: dict, enemies: list) -> bool:
    """Manages the whole combat.

    Args:
        gameState (dict): The game state
        enemy (list): The list of enemies

    Returns:
        bool: True for a victory, False for a defeat.
    """    
    res: bool = False
    while len(enemies) != 0 and gameState["health"] > 0:
        
    player_turn(gameState,enemies)
    for enemy in enemies:
        enemy_turn(gameState, enemy)
    
    return res