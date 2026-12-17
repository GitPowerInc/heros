from random import random,sample
from OUTILS.item import *
from OUTILS.display import *

shops: list = [
# Shop names and slotAmounts
    {
        "name": "Joe Mama",
        "floor": 1,
        "slots": 5,
        "reserved": ["silverKey"],
        "luck":[0.3, 0.67, 0.03, 0, 0], # probability of having respectively a common, uncommon, rare, epic or legendary item
        "pool": ["10healthPotion", "10manaPotion","amulet","armor"]
    },
    {
        "name": "Michel",
        "floor": 2,
        "slots": 5,
        "reserved": [],
        "luck": [0, 0.75, 0.24, 0.01, 0],
        "pool": ["weapon", "armor", "amulet", "10healthPotion", "10manaPotion"]
    },
    {
        "name": "Bron the Collector",
        "floor": 2,
        "slots": 5,
        "reserved": [],
        "luck": [0, 0.4, 0.4, 0.2, 0],
        "pool": ["weapon", "armor", "amulet", "10healthPotion", "10manaPotion"]
    },
    {
        "name": "XAE-12",
        "floor": 3,
        "slots": 5,
        "reserved": [],
        "luck": [0, 0, 0.3, 0.65, 0.05],
        "pool": ["weapon", "armor", "amulet", "healthPotion", "manaPotion"]
    },
    {
        "name": "Aquarium",
        "floor": 3,
        "slots": 4,
        "reserved": ["divingSuit"],
        "luck":[],
        "pool": ["oxygenFlask", "harpoon", "healthPotion"]
    },
    {
        "name": "the Last Airbender",
        "floor": 3,
        "slots": 5,
        "reserved": [],
        "luck": [0, 0, 0, 0.7, 0.3],
        "pool": ["weapon", "armor", "amulet", "healthPotion", "manaPotion"]
    },
]


def changeAmountConsumables(gameState:dict,kind:str,name:str,amount:int)->bool: # not satisfied with this function name, but I can't think of a better name.
    """Change the amount of consumables in the inventory for consumables, and if the value is negative,
    it checks whether or not the operation is possible (you can't get a negative amount of consumables).

    Args:
        gameState (dict): The game state, where the inventory for consumables is.
        kind (str): The consumable kind.
        name (str): The name of the consumable.
        amount (int): The amount of item to give (negative if you lose them)

    Returns:
        bool: Whether or not the operation was possible.
    """    
    res = True
    if name not in gameState["consumables"][kind]:
        if amount < 0:
            res = False
        else:
            gameState["consumables"][kind][name] = amount
    else:
        if (-amount) > gameState["consumables"][kind][name]:
            res = False
        else:
            gameState["consumables"][kind][name] += amount
    
    return res
        
    

def determineItems(gameState:dict, shopIndex:int)->list:
    """Randomly picks items in the item pool of a shop.

    Args:
        gameState (dict): The game state
        shopIndex (int): The index of the shop.

    Returns:
        list: The list of items picked, each item being a dictionnary.
    """    
    
    shop = shops[shopIndex]
    res = []
    nbRandomItems:int = shop["slots"] - len(shop["reserved"])
    pickedItemNames:list = sample(shop["pool"], min(nbRandomItems,len(shop["pool"])))
    pickedItemNames = shop["reserved"] + pickedItemNames

    for itemName in pickedItemNames:
        sumProbabilities = 0
        i = 0
        randomFloat = random()
        while randomFloat >= sumProbabilities:
            sumProbabilities += shop["luck"][i]
            if randomFloat < sumProbabilities:
                rarity = allRarities[i]
            i += 1
                
        res.append(dict())
        if itemName in ["weapon", "armor", "amulet"]:
            if itemName == "weapon":
                i = ["knight","archer","wizard"].index(gameState["class"])
                itemName = ["sword","bow","staff"][i]
            itemAmount = 1
            res[-1]["is consumable"] = False
            res[-1]["amount"] = 1
            sumProbabilities = 0
            i=0

            res[-1]["name"] = items[itemName][rarity]["name"]
            res[-1]["price"] = items[itemName][rarity]["price"]

        else:
            res[-1]["is consumable"] = True
            
            itemAmount:str = ""
            while itemName[0].isdigit():
                itemAmount += itemName[0]
                itemName = itemName[1:]

            if itemAmount == "":
                itemAmount = 1

            if len(items[itemName]) > 1:
                item = items[itemName][rarity]
            else:
                item = items[itemName][list(items[itemName].keys())[0]]
            res[-1]["amount"] = int(itemAmount)
            res[-1]["price"] = item["price"]
            res[-1]["name"] = item["name"]
            res[-1]["kind"] = item["kind"]
        
    return res


def listSellableItems(gameState:dict)->list:
    """Lists the items the player can sell.

    Args:
        gameState (dict): The game state.

    Returns:
        list: The list of items the user can sell, each item being a dictionnary.
    """
    res = []
    for itemName in gameState["inventory"]:
        itemDict = fetchItemFromName(itemName)
        res.append({"name":itemDict["name"], "price":itemDict["price"]//2, "amount":1, "kind":itemDict["kind"]})
    for itemKind in gameState["consumables"]:
        for itemName in gameState["consumables"][itemKind]:
            itemDict = fetchItemFromName(itemName)
            # print(itemName) # for debugging
            # print(itemDict) # for debugging
            res.append({"name":itemDict["name"], "price":itemDict["price"]//2, "amount":gameState["consumables"][itemKind][itemName], "kind":itemDict["kind"]})

    return res


def canBuySomething(gameState:dict, itemList:list)->bool:
    """Checks whether or not the player has enough gold to buy something in the shop.

    Args:
        gameState (dict): The game state
        itemList (list): The list of items

    Returns:
        bool: True if the user can buy something, False otherwise.
    """
    res = False
    i = 0
    while not res and i<len(itemList):
        if gameState["gold"] >= itemList[i]["price"]:
            res = True
        i += 1
    
    return res
    


def getItemChoice(gameState:dict, itemList:list, isSelling: bool=False)->str:
    """Asks the user about the item they want.

    Args:
        gameState (dict): The game state
        itemList (list): The list of items, each of them being stored as a dictionary.
        isSelling (bool): Whether or not the user sell item instead of buying.

    Returns:
        str: The name of the item.
    """    
    res = ""
    availableItems = []
    outputs = [""]
    for item in itemList:
        amountItem = ""
        if item["amount"] > 1:
            amountItem = " × " + str(item["amount"])
        availableItems.append(item["name"] + " (" + str(item["price"]) + " gold)" + amountItem)
        outputs.append("")
    availableItems.append("Back")
    
    while res == "":
        printText(f"You have {gameState["gold"]} gold.\n")
        indexChoice = getChoices(availableItems, outputs)
        if indexChoice == len(itemList): # Condition is satisfied if the user chose to stop buying
            res = ("Back",0)

        else:
            item = itemList[indexChoice]
            if item["price"]>gameState["gold"] and not isSelling:
                printText(f"You cannot afford to buy a {item["name"]}. You need {item["price"]-gameState["gold"]} more gold.\n")
                res = ""
            else:
                res = (item["name"],1)

            if item["amount"] > 1:
                correctInput = False
                while not correctInput and gameState["gold"] >= item["price"]:
                    amountBought = getAnswer(f"There are {int(item["amount"])} {item["name"]} {["for sale", "to sell"][int(isSelling)]}. How many do you want to {["buy", "sell"][int(isSelling)]}?")
                    if amountBought.isdigit():
                        amountBought = int(amountBought)
                        if amountBought >= 0 and amountBought <= item["amount"]:
                            correctInput = True
                        else:
                            display(f"Please enter a number between 0 and {int(item["amount"])}.")
                    else:
                        display("Please enter an integer.")
                
                if amountBought == 0:
                    printText(f"You don't buy any {item["name"]}... at least for now.\n")
                    res = ""
                
                else:
                    if item["price"] * amountBought > gameState["gold"] and not isSelling:
                        display(f"You cannot afford to buy {amountBought} {item["name"]}. You need {item["price"]*amountBought-gameState["gold"]} more gold.")
                        res = ""
                    else:
                        res = (item["name"],amountBought)
            
    return res


def sellItem(gameState:dict):
    """Let the user sell their items.

    Args:
        gameState (dict): The game state
    """
    chosenItemName = ""
    while chosenItemName != "Back":
        itemList = listSellableItems(gameState)
        chosenItemName, amountSold =  getItemChoice(gameState, itemList, isSelling=True)
        if chosenItemName != "Back":
            chosenItemStats = fetchItemFromName(chosenItemName)
            for item in itemList:
                if item["name"] == chosenItemName :
                    chosenItem = item
            if chosenItem["kind"] == "equipment":
                gameState["gold"] += chosenItem["price"]

                gameState["inventory"].remove(chosenItemName)
                printText(f"You sold {chosenItemName} for {chosenItem["price"]*amountSold} gold.")
            else:
                gameState["gold"] += chosenItem["price"] * amountSold
                chosenItem["amount"] -= amountSold
                gameState["consumables"][chosenItem["kind"]][chosenItem["name"]] -= amountSold
                
                if chosenItem["amount"] == 0:
                    itemList.remove(chosenItem)
                
                if gameState["consumables"][chosenItem["kind"]][chosenItem["name"]] == 0:
                    gameState["consumables"][chosenItem["kind"]].pop(chosenItem["name"])

                printText(f"You sold {amountSold} {chosenItemName} for {chosenItem["price"]} gold.\n")
        


def shop(gameState:dict, i:int)->None:
    """Manages the shops.

    Args:
        gameState (dict): The game state, where the inventories and gold are.
        i (int): Shop index
    """    
    shopInfo:dict = shops[i]
    name:str = shopInfo["name"]
    itemList:list = determineItems(gameState, i)
    loop:bool = True
    indexChoice = -1
    
    display(f"Hello, welcome to {name}'s shop! What would you like to do today?")
    
    while loop:
        if indexChoice == -1:
            indexChoice = getChoices(["Buy","Sell","Leave"],[""]*3)
        if indexChoice == 0:
            chosenItemName, amountBought = getItemChoice(gameState, itemList)
            if chosenItemName == "Back":
                indexChoice = -1
            else:
                for item in itemList:
                    if item["name"] == chosenItemName:
                        chosenItem = item

                if chosenItem["is consumable"]:
                    changeAmountConsumables(gameState, chosenItem["kind"], chosenItemName, amountBought)
                    printText(f"You bought {amountBought} {chosenItemName}\n")
                else:
                    gameState["inventory"].append(chosenItemName)
                    printText(f"You bought the {chosenItemName}\n")

                gameState["gold"] -= chosenItem["price"]*amountBought
                chosenItem["amount"] -= amountBought
                if chosenItem["amount"] == 0:
                    itemList.remove(chosenItem)
        
        elif indexChoice == 1:
            sellItem(gameState)
            indexChoice = -1

        elif indexChoice == 2:
            printText("Are you sure to leave the shop?\n")
            loop = bool(getChoices(["Yes","No"],[""]*2))
            indexChoice = -1

        else:
            print("Warning: unexpected case (in function shop)")