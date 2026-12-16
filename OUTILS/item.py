allRarities: list = ["common", "uncommon", "rare", "epic", "legendary"]
slotNames: list = ["weapon", "armor", "amulet"]

statKeys: list = [
    "phyStrength",
    "magicStrength",
    "phyDefense",
    "magicDefense",
    "spellAtk",
    "maxHealth",
    "maxMana",
]

statLabels: dict = {
    "phyStrength": "strength",
    "magicStrength": "magic strength",
    "phyDefense": "defence",
    "magicDefense": "magic defence",
    "spellAtk": "attack",
    "maxHealth": "max health",
    "maxMana": "max mana",
}

statDefaults: dict = {
    "phyStrength": 3,
    "magicStrength": 3,
    "phyDefense": 0,
    "magicDefense": 0,
    "spellAtk": 0,
    "maxHealth": 20,
    "maxMana": 0,
}

baseCapacity: int = 3


# ------------------------------------------------------------------ catalogue
items: dict = { #rename item_dict later
# ------------------------------------------------------------------ weapons
    "sword": {
        "common": {"name": "Wooden Sword", "price": 10, "kind":"equipment", "slot": "weapon", "spellAtk": 2},
        "uncommon": {"name": "Silver Sword", "price": 20, "kind":"equipment", "slot": "weapon", "spellAtk": 4},
        "rare": {"name": "Steelix Sword", "price": 35, "kind":"equipment", "slot": "weapon", "spellAtk": 6},
        "epic": {"name": "Blade of Heart", "price": 65, "kind":"equipment", "slot": "weapon", "spellAtk": 9},
        "legendary": {"name": "Lucky Sword", "price": 125, "kind":"equipment", "slot": "weapon", "spellAtk": 12},
    },
    "bow": {
        "common": {"name": "Wooden Bow", "price": 12, "kind":"equipment", "slot": "weapon", "spellAtk": 2},
        "uncommon": {"name": "BowBow", "price": 22, "kind":"equipment", "slot": "weapon", "spellAtk": 4},
        "rare": {"name": "Long Bow", "price": 40, "kind":"equipment", "slot": "weapon", "spellAtk": 6},
        "epic": {"name": "Windforce Bow", "price": 72, "kind":"equipment", "slot": "weapon", "spellAtk": 9},
        "legendary": {"name": "Heartseeker", "price": 138, "kind":"equipment", "slot": "weapon", "spellAtk": 12},
    },
    "staff": {
        "common": {"name": "Wooden Stick", "price": 10, "kind":"equipment", "slot": "weapon", "spellAtk": 2, "maxMana": 10},
        "uncommon": {"name": "Basic Staff", "price": 20, "kind":"equipment", "slot": "weapon", "spellAtk": 4, "maxMana": 20},
        "rare": {"name": "Crystal Staff", "price": 35, "kind":"equipment", "slot": "weapon", "spellAtk": 6, "maxMana": 35},
        "epic": {"name": "Runed Staff", "price": 65, "kind":"equipment", "slot": "weapon", "spellAtk": 9, "maxMana": 55},
        "legendary": {"name": "Recursive Staff", "price": 125, "kind":"equipment", "slot": "weapon", "spellAtk": 12, "maxMana": 80},
    },
# ------------------------------------------------------------------- armor
    "armor": {
        "common": {"name": "Leather Jacket", "price": 12, "kind":"equipment", "slot": "armor", "phyDefense": 2},
        "uncommon": {"name": "Bulletproof Vest", "price": 20, "kind":"equipment", "slot": "armor", "phyDefense": 4},
        "u-uncommon": {"name": "Silver Armor", "price": 20, "kind":"equipment", "slot": "armor", "phyDefense": 4},
        "rare": {"name": "Serpent Armor", "price": 40, "kind":"equipment", "slot": "armor", "phyDefense": 7},
        "epic": {"name": "Gaga Armor", "price": 75, "kind":"equipment", "slot": "armor", "phyDefense": 12},
        "legendary": {"name": "Bedrock Armor", "price": 145, "kind":"equipment", "slot": "armor", "phyDefense": 18}
    },
    "bow": {
        "common": {"name": "Wooden Bow", "price": 12, "slot": "weapon", "spellAtk": 2},
        "uncommon": {"name": "BowBow", "price": 22, "slot": "weapon", "spellAtk": 4},
        "rare": {"name": "Long Bow", "price": 40, "slot": "weapon", "spellAtk": 6},
        "epic": {"name": "Windforce Bow", "price": 72, "slot": "weapon", "spellAtk": 9},
        "legendary": {"name": "Heartseeker", "price": 138, "slot": "weapon", "spellAtk": 12},
        "common": {"name": "Wooden Bow", "price": 12, "kind":"equipment", "slot": "weapon", "spellAtk": 2},
        "uncommon": {"name": "BowBow", "price": 22, "kind":"equipment", "slot": "weapon", "spellAtk": 4},
        "rare": {"name": "Long Bow", "price": 40, "kind":"equipment", "slot": "weapon", "spellAtk": 6},
        "epic": {"name": "Windforce Bow", "price": 72, "kind":"equipment", "slot": "weapon", "spellAtk": 9},
        "legendary": {"name": "Heartseeker", "price": 138, "kind":"equipment", "slot": "weapon", "spellAtk": 12},
    },
    "staff": {
        "common": {"name": "Wooden Stick", "price": 10, "slot": "weapon", "spellAtk": 2, "maxMana": 10},
        "uncommon": {"name": "Basic Staff", "price": 20, "slot": "weapon", "spellAtk": 4, "maxMana": 20},
        "rare": {"name": "Crystal Staff", "price": 35, "slot": "weapon", "spellAtk": 6, "maxMana": 35},
        "epic": {"name": "Runed Staff", "price": 65, "slot": "weapon", "spellAtk": 9, "maxMana": 55},
        "legendary": {"name": "Recursive Staff", "price": 125, "slot": "weapon", "spellAtk": 12, "maxMana": 80},
        "common": {"name": "Wooden Stick", "price": 10, "kind":"equipment", "slot": "weapon", "spellAtk": 2, "maxMana": 10},
        "uncommon": {"name": "Basic Staff", "price": 20, "kind":"equipment", "slot": "weapon", "spellAtk": 4, "maxMana": 20},
        "rare": {"name": "Crystal Staff", "price": 35, "kind":"equipment", "slot": "weapon", "spellAtk": 6, "maxMana": 35},
        "epic": {"name": "Runed Staff", "price": 65, "kind":"equipment", "slot": "weapon", "spellAtk": 9, "maxMana": 55},
        "legendary": {"name": "Recursive Staff", "price": 125, "kind":"equipment", "slot": "weapon", "spellAtk": 12, "maxMana": 80},
    },
# ------------------------------------------------------------------- armor
    "armor": {
        "common": {"name": "Leather Jacket", "price": 12, "kind":"equipment", "slot": "armor", "phyDefense": 2},
        "uncommon": {"name": "Bulletproof Vest", "price": 20, "kind":"equipment", "slot": "armor", "phyDefense": 4},
        "u-uncommon": {"name": "Silver Armor", "price": 20, "kind":"equipment", "slot": "armor", "phyDefense": 4},
        "rare": {"name": "Serpent Armor", "price": 40, "kind":"equipment", "slot": "armor", "phyDefense": 7},
        "epic": {"name": "Gaga Armor", "price": 75, "kind":"equipment", "slot": "armor", "phyDefense": 12},
        "legendary": {"name": "Bedrock Armor", "price": 145, "kind":"equipment", "slot": "armor", "phyDefense": 18},
    },
    "amulet": {
        "common": {"name": "Copper Amulet", "price": 12, "slot": "amulet", "magicDefense": 2, "maxMana": 10},
        "uncommon": {"name": "Silver Amulet", "price": 25, "slot": "amulet", "magicDefense": 4, "maxMana": 20},
        "rare": {"name": "Gold Amulet", "price": 45, "slot": "amulet", "magicDefense": 7, "maxMana": 35},
        "epic": {"name": "Ruby Amulet", "price": 90, "slot": "amulet", "magicDefense": 12, "maxMana": 55},
        "legendary": {"name": "Soulstone Amulet", "price": 165, "slot": "amulet", "magicDefense": 18, "maxMana": 80},
    },
# ------------------------------------------------------------------- consumables
    "healthPotion": {
        "common": {"name": "Small Health Potion", "price": 9, "kind":"potion", "use": {"health": 20}},
        "uncommon": {"name": "Health Potion", "price": 18, "kind":"potion", "use": {"health": 40}},
        "rare": {"name": "Greater Health Potion", "price": 32, "kind":"potion", "use": {"health": 70}},
        "epic": {"name": "Mega Health Potion", "price": 54, "kind":"potion", "use": {"health": 120}},
        "legendary": {"name": "Dev Gods Health Potion", "price": 90, "kind":"potion", "use": {"health": 200}},
        "common": {"name": "Small Health Potion", "price": 9, "kind":"potion", "use": {"health": 20}},
        "uncommon": {"name": "Health Potion", "price": 18, "kind":"potion", "use": {"health": 40}},
        "rare": {"name": "Greater Health Potion", "price": 32, "kind":"potion", "use": {"health": 70}},
        "epic": {"name": "Mega Health Potion", "price": 54, "kind":"potion", "use": {"health": 120}},
        "legendary": {"name": "Dev Gods Health Potion", "price": 90, "kind":"potion", "use": {"health": 200}},
    },
    "manaPotion": {
        "common": {"name": "Small Mana Potion", "price": 9, "kind":"potion", "use": {"mana": 10}},
        "uncommon": {"name": "Mana Potion", "price": 18, "kind":"potion", "use": {"mana": 20}},
        "rare": {"name": "Greater Mana Potion", "price": 32, "kind":"potion", "use": {"mana": 35}},
        "epic": {"name": "Arcane Elixir", "price": 54, "kind":"potion", "use": {"mana": 60}},
        "legendary": {"name": "Star Draught", "price": 90, "kind":"potion", "use": {"mana": 100}},
    },
    "staminaPotion": {
        "common": {"name": "Small Stamina Potion", "price": 9, "kind":"potion", "use": {"stamina": 10}},
        "uncommon": {"name": "Stamina Potion", "price": 18, "kind":"potion", "use": {"stamina": 20}},
        "rare": {"name": "Greater Stamina Potion", "price": 32, "kind":"potion", "use": {"stamina": 35}},
        "epic": {"name": "Arcane Elixir", "price": 54, "kind":"potion", "use": {"stamina": 60}},
        "legendary": {"name": "Star Draught", "price": 90, "kind":"potion", "use": {"stamina": 100}},
    },
# -------------------------------------------------------------------- single-rarity items (quest, drops)
    "antidote": {"common": {"name": "Antidote", "price": 8, "kind":"potions", "use": {"clear": "poisoned"}, "desc": "clears poison"}},
    "silverKey": {"common": {"name": "Silver Key", "price": 12, "kind":"other", "flag": "silverKey", "desc": "opens the locked door on floor 1"}},
    "divingSuit": {"common": {"name": "Diving Suit", "price": 60, "kind":"equipment", "slot":"armor", "phyDefense": 5, "desc": "lets you dive in the lake"}},
    "oxygenFlask": {"common": {"name": "Oxygen Flask", "price": 20, "use": {"air": 1}, "desc": "one dive's worth of air"}},
    "harpoon": {"common": {"name": "Harpoon", "price": 35, "kind":"equipment", "slot": "weapon", "spellAtk": 6, "desc": "hurts the lake fish badly"}},
    "luckySword": {"legendary": {"name": "Lucky Sword", "price": 0, "slot": "weapon", "spellAtk": 12, "desc": "found in the secret room (81)"}},
    "monsterFang": {"common": {"name": "Monster Fang", "kind":"enemy drop", "price": 8, "desc": "a trophy, sell it"}},
    "jelly": {"common": {"name": "Jelly", "kind":"enemy drop", "price": 2, "desc": "a trophy, sell it"}},
    "goblin's tooth": {"common": {"name": "Goblin's tooth", "kind":"enemy drop", "price": 3, "desc": "a trophy, sell it"}},
    "rageChili": {"common": {"name": "Rage Chili", "kind":"enemy drop", "price": 50, "desc": "the pirate's trophy"}},
}

def fetchItemFromName(name:str):
    res = {}
    for itemType in items:
        for rarity in items[itemType]:
            if items[itemType][rarity]["name"] == name:
                res = items[itemType][rarity]
            
    return res