from random import sample

shops: list = [
# Shop names and slotAmounts
    {
        "name": "Joe Mama",
        "floor": 1,
        "slots": 3,
        "reserved": ["silverKey"],
        "pool": ["sword", "bow", "staff", "armor", "healthPotion", "manaPotion"],
    },
    {
        "name": "Michel",
        "floor": 2,
        "slots": 3,
        "reserved": [],
        "pool": ["sword", "bow", "staff", "armor", "amulet", "healthPotion", "manaPotion"],
    },
    {
        "name": "Bron the Collector",
        "floor": 2,
        "slots": 3,
        "reserved": [],
        "pool": ["sword", "bow", "staff", "armor", "amulet", "healthPotion", "manaPotion"],
    },
    {
        "name": "XAE-12",
        "floor": 3,
        "slots": 4,
        "reserved": [],
        "pool": ["sword", "bow", "staff", "armor", "amulet", "healthPotion", "manaPotion"],
    },
    {
        "name": "Aquarium",
        "floor": 3,
        "slots": 2,
        "reserved": ["divingSuit"],
        "pool": ["oxygenFlask", "harpoon", "healthPotion"],
    },
    {
        "name": "the Last Airbender",
        "floor": 3,
        "slots": 4,
        "reserved": [],
        "pool": ["sword", "bow", "staff", "armor", "amulet", "healthPotion", "manaPotion"],
    },
]

def shop(i:int)->None:
    """Manages the shops.

    Args:
        i (int): Shop index
    """    
# Combinaisons, listes d'items
    name=shops[0]["name"]
    items=[
        ["arrows","health potion", "silver armor","blablabla"],
        []
        ]
    #generate list of randomly picked items
    print ("Hello, welcome to {name}'s shop! What would you like to buy today?")