from random import random


"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import combat_dragon
"""
#tour par tour
#multi-enemy

def single_damage(strength, defense, spell_atk): #str depends on atk type
    dmg = spell_atk * strength * (10/(100+defense))
    return round(dmg+0.2*dmg*random()-0.1)
print(single_damage(50,25,25))


#def multi_damage():

def player_turn(gameState: dict, enemies: list[dict])->None:
    """Manages one turn of a fight

    Args:
        gameState (dict): The game state
        enemies (list[dict]): The list of enemies
    """    
    
    single_damage(strength, defense, spell_atk)
    
    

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
        
    
    return res


def combat_dragon(gameState: dict) -> bool:
    """Combat contre un dragon. Retourne True si le héros gagne."""
    monstre: dict = {"nom": "dragon", "vie": 20, "force": 4}
    res: bool = combat(gameState, monstre)
    return res


def combat_orc(gameState: dict) -> bool:
    """Combat contre un orc. Retourne True si le héros gagne."""
    monstre: dict = {"nom": "orc", "vie": 8, "force": 2}
    res: bool = combat(gameState, monstre)
    return res
