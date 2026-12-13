maxLevel:int = 20

#this is the XP that is needed to reach the next lvl! 
xpThresholds:list[int] = [0, 30, 60, 75, 105, 181, 267, 363, 469, 585, 711, 847, 993, 1149, 1315, 1491, 1677, 1873, 2079, 2295]

#list of tuples, each containing their corresponding lvl's: maxHealth, maxStamina, maxMana, phyStrength, magicStrength. AI Slop btw
levelStats:dict = {
    "knight": [
        (20, 10, 0, 7, 1),
        (35, 10, 0, 8, 1),
        (72, 11, 0, 8, 1),
        (131, 12, 0, 9, 1),
        (210, 12, 0, 9, 1),
        (289, 13, 0, 10, 1),
        (336, 14, 0, 10, 1),
        (376, 14, 0, 11, 1),
        (411, 15, 0, 11, 1),
        (444, 16, 0, 12, 1),
        (474, 17, 0, 12, 1),
        (503, 18, 0, 13, 1),
        (531, 18, 0, 13, 1),
        (557, 19, 0, 14, 1),
        (583, 20, 0, 14, 1),
        (608, 20, 0, 15, 1),
        (632, 21, 0, 15, 1),
        (655, 22, 0, 16, 1),
        (678, 23, 0, 16, 1),
        (700, 24, 0, 17, 1),
    ],
    "wizard": [
        (12, 7, 10, 1, 10),
        (22, 7, 10, 1, 11),
        (48, 8, 11, 1, 11),
        (89, 8, 12, 1, 12),
        (145, 9, 12, 1, 12),
        (201, 9, 13, 1, 13),
        (234, 10, 14, 1, 13),
        (262, 10, 14, 1, 14),
        (287, 11, 15, 1, 14),
        (310, 12, 16, 1, 15),
        (331, 13, 17, 1, 15),
        (351, 14, 18, 1, 16),
        (371, 14, 18, 1, 16),
        (389, 15, 19, 1, 17),
        (408, 16, 20, 1, 17),
        (425, 16, 20, 1, 18),
        (442, 17, 21, 1, 18),
        (458, 18, 22, 1, 19),
        (475, 19, 23, 1, 19),
        (490, 20, 24, 1, 20),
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
    while level < maxLevel and XP >= xpThresholds[level]:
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

def hasLeveledUp(gameState, earnedXP):
    if newLevel > currentLevel:
        #gameState["skillPoints"]+= newLevel-currentLevel
        return f"You have leveled up! You are now at level {newLevel}"
    else:
        return f"You have gained {earnedXP}"

def levelUp(gameState:dict, newLevel:int)->None:
    currentLevel=gameState["level"]
    if newLevel>maxLevel:
        newLevel=maxLevel
    if newLevel>currentLevel:
        currentStats = levelStats[gameState["class"]][currentLevel-1]
        newStats = levelStats[gameState["class"]][newLevel-1]

        gameState["maxHealth"] += newStats[0] - currentStats[0]
        gameState["maxStamina"] += newStats[1] - currentStats[1]
        gameState["maxMana"] += newStats[2] - currentStats[2]
        gameState["phyStrength"] += newStats[3] - currentStats[3]
        gameState["magicStrength"] += newStats[4] - currentStats[4]

        gameState["level"] = newLevel
        gameState["health"] = gameState["maxHealth"]
        

