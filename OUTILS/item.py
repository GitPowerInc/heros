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
items: dict = {
# ------------------------------------------------------------------ weapons
    "sword": {
        "common": {"name": "Wooden Sword", "price": 12, "slot": "weapon", "spellAtk": 12},
        "uncommon": {"name": "Iron Sword", "price": 30, "slot": "weapon", "spellAtk": 14},
        "rare": {"name": "Steel Sword", "price": 72, "slot": "weapon", "spellAtk": 17},
        "epic": {"name": "Silver Blade", "price": 168, "slot": "weapon", "spellAtk": 21},
        "legendary": {"name": "Lucky Sword", "price": 360, "slot": "weapon", "spellAtk": 25},
    },
    "bow": {
        "common": {"name": "Wooden Bow", "price": 14, "slot": "weapon", "spellAtk": 12},
        "uncommon": {"name": "Recurve Bow", "price": 35, "slot": "weapon", "spellAtk": 14},
        "rare": {"name": "Long Bow", "price": 84, "slot": "weapon", "spellAtk": 17},
        "epic": {"name": "Windforce Bow", "price": 196, "slot": "weapon", "spellAtk": 21},
        "legendary": {"name": "Heartseeker", "price": 420, "slot": "weapon", "spellAtk": 25},
    },
    "staff": {
        "common": {"name": "Wooden Stick", "price": 12, "slot": "weapon", "spellAtk": 11, "maxMana": 10},
        "uncommon": {"name": "Oat Staff", "price": 30, "slot": "weapon", "spellAtk": 13, "maxMana": 20},
        "rare": {"name": "Crystal Staff", "price": 72, "slot": "weapon", "spellAtk": 16, "maxMana": 35},
        "epic": {"name": "Runed Staff", "price": 168, "slot": "weapon", "spellAtk": 20, "maxMana": 55},
        "legendary": {"name": "Recursive Staff", "price": 360, "slot": "weapon", "spellAtk": 24, "maxMana": 80},
    },
# ------------------------------------------------------------------- armour
    "armor": {
        "common": {"name": "Leather Jacket", "price": 14, "slot": "armor", "phyDefense": 2},
        "uncommon": {"name": "Silver Armor", "price": 35, "slot": "armor", "phyDefense": 4},
        "uncommon": {"name": "Bulletproof Vest", "price": 35, "slot": "armor", "phyDefense": 4},
        "rare": {"name": "Serpent Armor", "price": 84, "slot": "armor", "phyDefense": 7},
        "epic": {"name": "Gaga Armor", "price": 196, "slot": "armor", "phyDefense": 12},
        "legendary": {"name": "Bedrock Armor", "price": 420, "slot": "armor", "phyDefense": 18},
    },
    "amulet": {
        "common": {"name": "Copper Amulet", "price": 16, "slot": "amulet", "magicDefense": 2, "maxMana": 10},
        "uncommon": {"name": "Silver Amulet", "price": 40, "slot": "amulet", "magicDefense": 4, "maxMana": 20},
        "rare": {"name": "Gold Amulet", "price": 96, "slot": "amulet", "magicDefense": 7, "maxMana": 35},
        "epic": {"name": "Ruby Amulet", "price": 224, "slot": "amulet", "magicDefense": 12, "maxMana": 55},
        "legendary": {"name": "Soulstone Amulet", "price": 480, "slot": "amulet", "magicDefense": 18, "maxMana": 80},
    },
# ------------------------------------------------------------------- consumables
    "healthPotion": {
        "common": {"name": "Small Potion", "price": 8, "use": {"health": 20}},
        "uncommon": {"name": "Potion", "price": 20, "use": {"health": 40}},
        "rare": {"name": "Greater Potion", "price": 48, "use": {"health": 70}},
        "epic": {"name": "Elixir", "price": 112, "use": {"health": 120}},
        "legendary": {"name": "Phoenix Tear", "price": 240, "use": {"health": 200}},
    },
    "manaPotion": {
        "common": {"name": "Small Mana Potion", "price": 8, "use": {"mana": 10}},
        "uncommon": {"name": "Mana Potion", "price": 20, "use": {"mana": 20}},
        "rare": {"name": "Greater Mana Potion", "price": 48, "use": {"mana": 35}},
        "epic": {"name": "Arcane Elixir", "price": 112, "use": {"mana": 60}},
        "legendary": {"name": "Star Draught", "price": 240, "use": {"mana": 100}},
    },
# -------------------------------------------------------------------- starting gear (given, not sold)
    "woodenSword": {"common": {"name": "Wooden Sword", "price": 0, "slot": "weapon", "spellAtk": 10, "desc": "the knight's first blade"}},
    "woodenStick": {"common": {"name": "Wooden Stick", "price": 0, "slot": "weapon", "spellAtk": 10, "desc": "the wizard's first focus"}},
    "woodenBow": {"common": {"name": "Wooden Bow", "price": 0, "slot": "weapon", "spellAtk": 10, "desc": "the archer's first bow"}},
# -------------------------------------------------------------------- single-rarity items (quest, drops)
    "antidote": {"common": {"name": "Antidote", "price": 8, "use": {"clear": "poisoned"}, "desc": "clears poison"}},
    "silverKey": {"common": {"name": "Silver Key", "price": 60, "flag": "silverKey", "desc": "opens the locked door on floor 1"}},
    "divingSuit": {"common": {"name": "Diving Suit", "price": 90, "phyDefense": 5, "desc": "lets you dive in the lake"}},
    "oxygenFlask": {"common": {"name": "Oxygen Flask", "price": 35, "use": {"air": 1}, "desc": "one dive's worth of air"}},
    "harpoon": {"common": {"name": "Harpoon", "price": 40, "slot": "weapon", "spellAtk": 16, "desc": "hurts the lake fish badly"}},
    "luckySword": {"legendary": {"name": "Lucky Sword", "price": 0, "slot": "weapon", "spellAtk": 28, "desc": "found in the secret room (81)"}},
    "monsterFang": {"common": {"name": "Monster Fang", "price": 8, "desc": "a trophy, sell it"}},
    "jelly": {"common": {"name": "Jelly", "price": 2, "desc": "a trophy, sell it"}},
    "pirateChili": {"common": {"name": "Pirate Chili", "price": 50, "desc": "the pirate's trophy"}},
}