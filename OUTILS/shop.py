from random import sample

shops: dict = {
# Shop names and slotAmounts
    1: {
        "name": "John",
        "floor": 1,
        "slots": 3,
        "reserved": ["silverKey"],
        "pool": ["sword", "bow", "staff", "armor", "healthPotion", "manaPotion"],
    },
    2: {
        "name": "Michel",
        "floor": 2,
        "slots": 3,
        "reserved": [],
        "pool": ["sword", "bow", "staff", "armor", "amulet", "healthPotion", "manaPotion"],
    },
    3: {
        "name": "the Collector",
        "floor": 2,
        "slots": 3,
        "reserved": [],
        "pool": ["sword", "bow", "staff", "armor", "amulet", "healthPotion", "manaPotion"],
    },
    4: {
        "name": "the Merchant",
        "floor": 3,
        "slots": 4,
        "reserved": [],
        "pool": ["sword", "bow", "staff", "armor", "amulet", "healthPotion", "manaPotion"],
    },
    5: {
        "name": "the Diver",
        "floor": 3,
        "slots": 2,
        "reserved": ["divingSuit"],
        "pool": ["oxygenFlask", "harpoon", "healthPotion"],
    },
    6: {
        "name": "the Last Merchant",
        "floor": 3,
        "slots": 4,
        "reserved": [],
        "pool": ["sword", "bow", "staff", "armor", "amulet", "healthPotion", "manaPotion"],
    },
}

def shop(index):
    """Manages the shops.

    Args:
        i (int): The index of the shop.
    """    
# Combinaisons, listes d'items
    name=["John","Michel"]
    i=index
    items=[
        ["arrows","health potion", "silver armor","blablabla"],
        []
        ]
    
    print ("Hello, welcome to {name[i]}'s shop! What would you like to buy today.")




