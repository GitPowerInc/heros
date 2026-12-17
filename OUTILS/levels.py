maxLevel:int = 20

#this is the XP that is needed to reach the next lvl! 
xpThresholds:list[int] = [0, 30, 60, 105, 161, 220, 287, 363, 469, 585, 711, 847, 993, 1149, 1315, 1491, 1677, 1873, 2079, 2295]

#list of tuples, each containing their corresponding lvl's: maxHealth, maxStamina, maxMana, phyStrength, magicStrength. AI Slop btw
levelStats:dict = {
    "knight": [
        (20, 10, 7, 7, 1),
        (35, 10, 7, 8, 1),
        (72, 11, 7, 8, 1),
        (131, 12, 7, 9, 1),
        (210, 12, 7, 9, 1),
        (289, 13, 8, 10, 1),
        (336, 14, 8, 10, 1),
        (376, 14, 8, 11, 1),
        (411, 15, 8, 11, 1),
        (444, 16, 8, 12, 1),
        (474, 17, 9, 12, 1),
        (503, 18, 9, 13, 1),
        (531, 18, 9, 13, 1),
        (557, 19, 9, 14, 1),
        (583, 20, 9, 14, 1),
        (608, 20, 10, 15, 1),
        (632, 21, 10, 15, 1),
        (655, 22, 10, 16, 1),
        (678, 21, 10, 16, 1),
        (700, 24, 10, 17, 1),
    ],
    "wizard": [
        (12, 10, 10, 1, 10),
        (22, 10, 10, 1, 11),
        (48, 11, 11, 1, 11),
        (89, 11, 12, 1, 12),
        (145, 12, 12, 1, 12),
        (201, 12, 13, 1, 13),
        (234, 13, 14, 1, 13),
        (262, 13, 14, 1, 14),
        (287, 14, 15, 1, 14),
        (310, 15, 16, 1, 15),
        (331, 16, 17, 1, 15),
        (351, 17, 18, 1, 16),
        (371, 17, 18, 1, 16),
        (389, 18, 19, 1, 17),
        (408, 19, 20, 1, 17),
        (425, 19, 20, 1, 18),
        (442, 20, 21, 1, 18),
        (458, 21, 22, 1, 19),
        (475, 22, 23, 1, 19),
        (490, 23, 24, 1, 20),
    ],
    "archer": [
        (18, 8, 6, 7, 1),
        (33, 8, 6, 8, 1),
        (66, 9, 7, 8, 1),
        (119, 9, 7, 9, 1),
        (190, 10, 8, 9, 1),
        (261, 10, 8, 10, 1),
        (303, 11, 9, 10, 1),
        (339, 11, 9, 11, 1),
        (370, 12, 10, 11, 1),
        (400, 13, 11, 12, 1),
        (427, 14, 12, 12, 1),
        (453, 15, 13, 13, 1),
        (478, 15, 13, 13, 1),
        (502, 16, 14, 14, 1),
        (525, 17, 15, 14, 1),
        (547, 17, 15, 15, 1),
        (569, 18, 16, 15, 1),
        (590, 19, 17, 16, 1),
        (610, 20, 18, 16, 1),
        (630, 20, 18, 17, 1),
    ],
}



def getLevel(XP:int)->int: #uh, gets level
    level:int = 1
    while level < maxLevel and XP >= xpThresholds[level]: #handles levelup when exceeding threshold
        level += 1
    return level

def xpNeeded(level:int)->int: #uh, gets required xp to required
    res:int=0
    if level < 1:
        res=0
    elif level > maxLevel:
        res=xpThresholds[maxLevel-1]
    else: res=xpThresholds[level-1]
    return res
#asks for amount of XP and then returns 

def hasLeveledUp(gameState:dict, newLevel:int)->bool: #checks if has leveld up
    res:bool = False
    if newLevel>gameState["level"]:
        res = True
    return res

def levelUp(gameState:dict, newLevel:int)->None:
    currentLevel=gameState["level"]
    if newLevel>maxLevel:
        newLevel=maxLevel
    if newLevel>currentLevel: #makes a delta for each stat so the table doesn't undo the stats that have been set elsewhere
        currentStats = levelStats[gameState["class"]][currentLevel-1]
        newStats = levelStats[gameState["class"]][newLevel-1]

        gameState["maxHealth"] += newStats[0] - currentStats[0]
        gameState["maxStamina"] += newStats[1] - currentStats[1]
        gameState["maxMana"] += newStats[2] - currentStats[2]
        gameState["phyStrength"] += newStats[3] - currentStats[3]
        gameState["magicStrength"] += newStats[4] - currentStats[4]

        gameState["level"] = newLevel
        gameState["health"] = gameState["maxHealth"]
        #gameState["XP"] = 0 #either this or 
        

