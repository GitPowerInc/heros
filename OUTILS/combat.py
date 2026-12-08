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
        May be phyStrengh ou magicStrengh depending on the attack kind.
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
        
        availableAttacks += ["Regen mana/stamina"]
        outputs += ["You chose to regen mana or stamina"]

        while res == -1:
            printText("Choose an attack:\n")
            i = getChoices(availableAttacks,outputs)

            attackName = availableAttacks[i]
            if attackName != availableAttacks[-1]:
                attack = attacks[gameState["class"]][availableAttacks[i]]
                stamina = gameState["stamina"]
                mana = gameState["mana"]
                cost = attack["cost"]
                

                if attack["kind"] == "phy":
                    if cost > stamina:
                        printText("You cannot use this attack because you don't have enough stamina. You can get some with the last option.\n")
                    else:
                        gameState["stamina"] -= cost
                        res = attackName

                elif attack["kind"] == "magic":
                    if cost > mana:
                        printText("You cannot use this attack because you don't have enough mana. You can get some with the last option.\n")
                    else:
                        gameState["mana"] -= cost
                        res = attackName
            elif attackName == availableAttacks[-1]:
                res = attackName

    return res
                
def chooseEnemies(nb_targets:int, enemies:int, attackName:str)->list: # I used prints and inputs, we will have to replace by our display functions.
    res:list=[]
    enemyChoicesStr:str = f"Who do you want to attack? You can attack {nb_targets} enemies with {attackName}. Here is the list of enemies:\n"
    for i in range(len(enemies)):
        enemyChoicesStr += str(i+1) + " - " + enemies[i]["name"] + "     "
    print(enemyChoicesStr)
    
    while len(res) < len(enemies) and len(res) < nb_targets:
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
            display("Incorrect input.")
            printText(enemyChoicesStr)

    return res

def playerTurn(gameState: dict, enemies: list[dict])->None:
    """Manages one turn of a fight

    Args:
        gameState (dict): The game state
        enemies (list[dict]): The list of enemies
    """    
    attackName:str = chooseAttack(gameState)
    if attackName == "Regen mana/stamina":
        regen(gameState)
    else:
        attack = attacks[gameState["class"]][attackName]
        targets:list = chooseEnemies(attack["nb_targets"],enemies,attackName)
        
        if attack["kind"]=="phy":
            atkStrength = gameState["phyStrength"]
            enemyKey = "phyDefense"
        elif attack["kind"]=="magic":
            atkStrength = gameState["magicStrength"]
            enemyKey = "magicDefense"
            

        for i in targets:
            enemy = enemies[i]
            if random() > enemy["dodge"]:
                damage = single_damage(atkStrength, enemy[enemyKey], attack["damage"])
                enemy["health"] -= damage
                printText(f"You deal {damage} damage to {enemy["name"]} with {attackName}.\n")
                if enemy["health"] <= 0:
                    for item in enemy["drop"]:

                        if item not in list(gameState["consumables"].keys()):
                            gameState["consumables"][item["name"]] = 0
                            
                        nbItemBefore = gameState["consumables"][item["name"]]
                        gameState["consumables"][item["name"]] += item["number"].__floor__()
                        if item["number"]-item["number"].__floor__()>random():
                            gameState["consumables"][item["name"]] += 1
                        
                        printText(f"You got {gameState["consumables"][item["name"]]-nbItemBefore} {item["name"]} from {enemy["name"]}.\n")
                        
                    enemies.pop(i)


def enemyTurn(gameState:dict, enemy:dict):
    #to do
    attackIndex = 0
    attack = enemy["attacks"][attackIndex]
    if not hasDodged(gameState):
        if attack["kind"] == "phy":
            damage = single_damage(enemy["phyStrength"], gameState["phyDefense"], attack["power"])
        elif attack["kind"] == "magic":
            damage = single_damage(enemy["phyStrength"], gameState["phyDefense"], attack["power"])
        else:
            print("Issue: attack kind is neither phy nor magic.")
        gameState["health"] -= damage
        printText(f"{enemy["name"]} deals {damage} damage to you with {attack["name"]}.\n")
    else:
        printText("You dodged your opponent's attack.")



def combat(gameState: dict, enemies: list) -> bool:
    """Manages the whole combat.

    Args:
        gameState (dict): The game state
        enemy (list): The list of enemies

    Returns:
        bool: True for a victory, False for a defeat.
    """    
    res: bool = False
    enemiesStr = ""
    for enemy in enemies:
        if enemiesStr != "":
            enemiesStr += ", "
        enemiesStr += enemy["name"]
    
    display(f"You start to fight {enemiesStr}.")
    
    while len(enemies) > 0 and gameState["health"] > 0:
        playerTurn(gameState,enemies)
        for enemy in enemies:
            if "noAttack" not in enemy["specialAbilities"]:
                enemyTurn(gameState, enemy)
    
    if gameState["health"] > 0:
        res = True
        display(f"You won the combat against {enemiesStr}.")
        gameState["stamina"] += round(gameState["maxStamina"]/10) + 3
        if gameState["stamina"] > gameState["maxStamina"]:
            gameState["stamina"] = gameState["maxStamina"]
    
    elif gameState["health"] <= 0:
        display(f"You died to {enemiesStr}.")
        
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

def regen(gameState:dict):
    if gameState["class"] == "knight":
        staminaGain:int = round(gameState["maxStamina"]/10) + 3
        gameState["stamina"] += staminaGain
        if gameState["stamina"] > gameState["maxStamina"]:
            gameState["stamina"] = gameState["maxStamina"]
        printText(f"You gained {staminaGain} stamina.")

    elif gameState["class"] == "wizard":
        manaGain = round(gameState["maxMana"]/10) + 3
        gameState["mana"] += manaGain
        if gameState["mana"] > gameState["mana"]:
            gameState["stamina"] = gameState["maxMana"]
        printText(f"You gained {manaGain} mana.")

    elif gameState["class"] == "archer":
        staminaGain:int = round(gameState["maxStamina"]/10) + 3
        manaGain:int = round(gameState["maxMana"]/10) + 3
        printText(f"If you regenerate stamina, you will get {staminaGain}.")
        printText(f"If you regenerate mana, you will get {manaGain}.")
        i = getChoices(["Regenerate stamina","Regenerate mana"],[f"You gained {staminaGain} stamina.",f"You gained {manaGain} stamina."])
        if i == 0:
            gameState["stamina"] += staminaGain
            if gameState["stamina"] > gameState["maxStamina"]:
                gameState["stamina"] = gameState["maxStamina"]

        elif i == 0:
            gameState["mana"] += manaGain
            if gameState["mana"] > gameState["maxMana"]:
                gameState["mana"] = gameState["maxMana"]
        
    else:
        printText("Error: class is not supported")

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