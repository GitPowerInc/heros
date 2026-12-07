from random import random, randint, choice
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

def chooseAttack(gameState:dict)->str:
    res:int = -1
    availableAttacks = []
    outputs = []
    for availableAttack in list(attacks[gameState["class"]].keys()):
        if availableAttack in gameState["unlockedAttacks"]:
            availableAttacks += [availableAttack]
            outputs += ["You chose " + availableAttack]

        while res == -1:
            printText("Choose an attack:\n")
            i = getChoices(availableAttacks,outputs)-1
            attack = attacks [gameState["class"]][availableAttacks[i]]
            attackName = availableAttacks[i]
            stamina = gameState["stamina"]
            mana = gameState["mana"]
            cost = attack["cost"]
            

            if attack["type"] == "phy":
                if cost > stamina:
                    printText("You cannot use this attack because you don't have enough stamina.")
                else:
                    gameState["stamina"] -= cost
                    res = attackName

            elif attack["type"] == "magic":
                if cost > mana:
                    printText("You cannot use this attack because you don't have enough mana.")
                else:
                    gameState["mana"] -= cost
                    res = attackName
        
    return res
                
def chooseEnemies(nb_targets:int, enemies:int)->list: # I used prints and inputs, we will have to replace by our display functions.
    res:list=[]
    enemyChoicesStr:str = f"Who do you want to attack? You can attack {nb_targets} enemies. Here is the list of enemies:\n"
    for i in range(len(enemies)):
        enemyChoicesStr += str(i+1) + " - " + enemies[i]["name"] + "     "
    print(enemyChoicesStr)
    
    while len(res) < len(enemies) and len(res) < nb_targets:
        print()
        lastInput:str = input("> ")
        isCorrectInput:bool = False
        
        for i in range(len(enemies)):
            if lastInput == str(i+1):
                isCorrectInput = True
                if i not in res:
                    res.append(i)
                else:
                    res.remove(i)
        
        if not isCorrectInput:
            print("Incorrect input.")
            print(enemyChoicesStr)

    return res

def playerTurn(gameState: dict, enemies: list[dict])->None:
    """Manages one turn of a fight

    Args:
        gameState (dict): The game state
        enemies (list[dict]): The list of enemies
    """    
    attackName:dict = chooseAttack(gameState)
    attack = attacks[gameState["class"]][attackName]
    targets:list = chooseEnemies(attack["nb_targets"],enemies)
    
    if attack["type"]=="phy":
        atkStrength = gameState["phyStrength"]
        enemyKey = "phyDefense"
    elif attack["type"]=="magic":
        atkStrength = gameState["magicStrength"]
        enemyKey = "magicDefense"
        

    for i in targets:
        enemy = enemies[i]
        if random() > enemy["dodge"]:
            damage = single_damage(atkStrength, enemy[enemyKey], attack["damage"])
            enemy["health"] -= damage
            print(f"You deal {damage} damage to {enemy["name"]}")
            if enemy["health"] <= 0:
                for item in enemy["drop"].keys:
                    if item not in gameState["stuffInventory"].keys:
                        gameState["stuffInventory"][item] = 0
                        
                    nbItemBefore = gameState["stuffInventory"][item]
                    gameState["stuffInventory"][item] += enemy["drop"][item].__floor__
                    if enemy["drop"][item]-enemy["drop"][item].__floor__>random():
                        gameState["stuffInventory"][item] += 1
                    
                    print(f"You got {gameState["stuffInventory"][item]-nbItemBefore} {item}.")
                    
                enemies.pop(i)


def enemyTurn(gameState:dict, enemy:dict):
    #to do
    attackIndex = choice(enemy["attacks"])
    attack = enemy["attacks"][attackIndex]
    if random() > gameState["dodge"]:
        if attack["kind"] == "phy":
            damage = single_damage(enemy["phyStrength"], gameState["phyDefense"], attack["power"])
        elif attack["kind"] == "magic":
            damage = single_damage(enemy["phyStrength"], gameState["phyDefense"], attack["power"])
        else:
            print("Issue: attack kind is neither phy nor magic.")
    else:
        print("You dodged your opponent's attack.")
        
    player["health"] -= damage
    print(f"{enemy["name"]} deals {damage} damage to you.")
    

def combat(gameState: dict, enemies: list) -> bool:
    """Manages the whole combat.

    Args:
        gameState (dict): The game state
        enemy (list): The list of enemies

    Returns:
        bool: True for a victory, False for a defeat.
    """    
    res: bool = False
    while len(enemies) > 0 and gameState["health"] > 0:
        playerTurn(gameState,enemies)
        for enemy in enemies:
            if "noAttack" not in enemy["specialAbilities"]:
                enemyTurn(gameState, enemy)
        
        return res

def hasDodged(target:dict)->bool:
    """returns True/false"""
    res:bool=False
    if random() < target["dodge"]: # Seems more simple to me
        res = True
    target["lastHit"] = 0
    target["lastMissed"] = res
    return res

def appliedDmg(target:dict, amount:int)->int:
    applied:int = amount
    if applied<0:
        applied = 0  
    target["health"] = target["health"] - applied
    if target["health"]<0:
        target["health"] = 0
    target["lastHit"] = applied
    target["lastMissed"] = False #used to print dodge in ascii
    return applied

def getBox(rows:list, height:int, width:int)->list:
    res: list=[]
    top: int= height-len(rows) #starts printing from top and not bottom so cars aren't flying lol
    for i in range(height):
        if i<top:
            res.append(" "*width)
        else:
            row: str= rows[i-top]
            left: int= max(0, (width-len(row))//2)
            res.append(" "*left + row + " "*max(0, width-left-len(row)))
    return res