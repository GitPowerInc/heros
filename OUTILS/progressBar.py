from OUTILS import levels
from OUTILS.display import *
# health, xp, hunger, stamina, mp

#[+++++++++------] (red, blue, purple etc)

barLength:int=15
filled:str="+"
empty:str="-"
defaultColor:str="\033[0m"
stats:list=["health", "stamina", "mana", "XP"]
colors:dict={
    "health": "\033[31m",  #red
    "mana": "\033[35m",  #purple
    "stamina": "\033[33m",  #blue
    "XP": "\033[34m",  #yellow
}

def getProg(stat:str,gameState:dict) -> list:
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

def bar(gameState:dict,stat:str) -> str:
    prog:list = getProg(stat,gameState)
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

def padding(text:str,width:int)->str:
    res:str=text
    while len(res)<width:
        res+=" "
    return res

def showBar(gameState:dict, stat:str="XP", spaces:int=0, horizontal:bool=True) -> None:
    if horizontal:
        end:str="    "
    else:
        end:str="\n"

    prog:list = getProg(stat,gameState)
    numbers:str = f"{str(prog[0])}/{str(prog[1])}"
    if stat=="XP":
        if prog[1]==0:
            numbers="max"
        if not horizontal:
            numbers = padding(numbers,5)
        numbers += "   level " + str(gameState["level"])
    else:
        if not horizontal:
            numbers = padding(numbers,7)
        numbers += " " + str(stat)
    print(" "*spaces + bar(gameState,stat) + " " + numbers , end=end)

def showBars(gameState:dict, spaces:int=0, horizontal:bool=True) -> None:
    for stat in stats:
        if stat!="XP" or horizontal==False:
            showBar(gameState,stat,spaces,horizontal)
    if horizontal:
        print()
    else:
        pause()
