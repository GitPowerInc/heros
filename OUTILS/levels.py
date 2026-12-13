import numpy as np
maxLevel:int = 20

#this is the XP that is needed to reach the next lvl! 
xpThresholds:list[int] = [0, 30, 60, 100, 160, 260, 360, 470, 590, 720, 860, 1010, 1170, 1340, 1500, 1670, 1850, 2030, 2200, 2280]

#list of tuples, each containing their corresponding lvl's: maxHealth, maxStamina, maxMana, phyStrength, magicStrength. AI Slop btw
levelStats : dict = {
    "knight": [
        (21, 10, 0, 7, 1),
        (56, 10, 0, 8, 1),
        (91, 11, 0, 8, 1),
        (126, 12, 0, 9, 1),
        (161, 12, 0, 9, 1),
        (196, 13, 0, 10, 1),
        (231, 14, 0, 10, 1),
        (266, 14, 0, 11, 1),
        (301, 15, 0, 11, 1),
        (336, 16, 0, 12, 1),
        (371, 17, 0, 12, 1),
        (406, 18, 0, 13, 1),
        (441, 18, 0, 13, 1),
        (476, 19, 0, 14, 1),
        (511, 20, 0, 14, 1),
        (546, 20, 0, 15, 1),
        (581, 21, 0, 15, 1),
        (616, 22, 0, 16, 1),
        (651, 23, 0, 16, 1),
        (686, 24, 0, 17, 1),
    ],
    "wizard": [
        (12, 7, 10, 1, 10),
        (36, 7, 10, 1, 11),
        (60, 8, 11, 1, 11),
        (84, 8, 12, 1, 12),
        (108, 9, 12, 1, 12),
        (132, 9, 13, 1, 13),
        (156, 10, 14, 1, 13),
        (180, 10, 14, 1, 14),
        (204, 11, 15, 1, 14),
        (228, 12, 16, 1, 15),
        (252, 13, 17, 1, 15),
        (276, 14, 18, 1, 16),
        (300, 14, 18, 1, 16),
        (324, 15, 19, 1, 17),
        (348, 16, 20, 1, 17),
        (372, 16, 20, 1, 18),
        (396, 17, 21, 1, 18),
        (420, 18, 22, 1, 19),
        (444, 19, 23, 1, 19),
        (468, 20, 24, 1, 20),
    ],
    "archer": [
        (20, 8, 6, 7, 1),
        (50, 8, 6, 8, 1),
        (80, 9, 7, 8, 1),
        (110, 9, 7, 9, 1),
        (140, 10, 8, 9, 1),
        (170, 10, 8, 10, 1),
        (200, 11, 9, 10, 1),
        (230, 11, 9, 11, 1),
        (260, 12, 10, 11, 1),
        (290, 13, 11, 12, 1),
        (320, 14, 12, 12, 1),
        (350, 15, 13, 13, 1),
        (380, 15, 13, 13, 1),
        (410, 16, 14, 14, 1),
        (440, 17, 15, 14, 1),
        (470, 17, 15, 15, 1),
        (500, 18, 16, 15, 1),
        (530, 19, 17, 16, 1),
        (560, 20, 18, 16, 1),
        (590, 20, 18, 17, 1),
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
        

