from OUTILS import levels
# health, xp, hunger, stamina, mp

#[+++++++++------] (red, blue, purple etc)

barLength:int=15
filled:str="+"
empty:str="-"
defaultColor:str="\033[0m"
stats:list=["health", "mana", "stamina", "XP"]
colors:dict={
    "health": "\033[31m",  #red
    "mana": "\033[35m",  #purple
    "stamina": "\033[33m",  #blue
    "XP": "\033[34m",  #yellow
}

def getProg(stat:str,gameState: dict) -> list:
    """
    fetch min and max for the bar 
    """    
    res:list=[]
    current:int=gameState[stat]
    top:int=0
    if stat=="XP":
        level:int = levels.getLevel(gameState["XP"])
        startXP:int = levels.xpNeeded(level)
        current=gameState["XP"]-startXP
        top=levels.xpNeeded(level+1) - startXP
        if level==levels.maxLevel:
            top=0
            current=0
    else:
        top=gameState["max"+stat.capitalize()]
    res.append(current)
    res.append(top)
    return res

def bar(stat:str,gameState: dict) -> str:
    prog:list = getProg(stat, gameState)
    nbPlus:int = 0
    if prog[1]>0:
        nbPlus=round(prog[0]/prog[1]*barLength)
    if stat=="XP":
        if levels.getLevel(gameState["XP"])==levels.maxLevel:
            nbPlus=barLength
    nbPlus=max(0,min(barLength,nbPlus))
    nbMinus:int = barLength-nbPlus
    res:str = colors[stat] + "[" + filled*nbPlus + empty*nbMinus + "]"
    res+=defaultColor
    return res

def showBars(gameState: dict) -> None:
    for stat in stats:
        prog:list = getProg(stat, gameState)
        numbers:str = str(prog[0]) + "/" + str(prog[1])
        if stat=="XP":
            if prog[1]==0:
                numbers="max"
            numbers += "   level " + str(gameState["level"])
        else:
            numbers+="\t " + str(stat)
        print(" "*8 + bar(stat, gameState) + " " + numbers)

def xpBar(gameState: dict) -> str:
    prog:list = getProg("XP", gameState)
    numbers:str = str(prog[0]) + "/" + str(prog[1])
    if prog[1]==0:
        numbers="max"
    res:str = bar("XP",gameState) + " " + numbers + "   level " + str(gameState["level"])
    return res