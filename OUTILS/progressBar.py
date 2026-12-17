from OUTILS import levels
from OUTILS.display import *
# health, xp, hunger, stamina, mp

#[+++++++++------] (red, blue, purple etc)

barLength:int=15 #this kind of feels like cheating, technically not global variables tho
filled:str="■"
empty:str=" "
defaultColor:str="\033[0m"
stats:list=["health", "stamina", "mana", "XP"]
colors:dict={
    "health": "\033[31m",  #red
    "mana": "\033[35m",  #purple
    "stamina": "\033[33m",  #blue
    "XP": "\033[34m",  #yellow
}

def getProg(stat:str,gameState:dict) -> list:
    """fetch a stat's current and max (progress), mainly useful for the bar 

    Args:
        stat (str): what stat you want the progress for
        gameState (dict): user game state

    Returns:
        list: a list containing current and max values for stat
    """
    res:list=[]
    current:int=gameState[stat]
    top:int=0
    if stat=="XP": #reserved for XP, as it needs to recalculate relative level scale from absolute XP earned
        level:int = levels.getLevel(gameState["XP"])
        startXP:int = levels.xpNeeded(level) #this sets the floor for the current level, kind of the new 0
        current=gameState["XP"]-startXP #actually computes it, based on your totalXP
        top=levels.xpNeeded(level+1) - startXP #basically the xp to reach next level/floor
        if level==levels.maxLevel:
            top=0
            current=0
    else:
        top=gameState["max"+stat.capitalize()]
    res.append(current)
    res.append(top)
    return res

def bar(gameState:dict,stat:str) -> str: #the famous bar we just talked abt btw (i don't use arch btw, fedora better btw)
    """Prints the raw stat bar, based on user progress

    Args:
        gameState (dict): self-explanatory
        stat (str): trivial, even

    Returns:
        str: returns the printed bar as a string, so it can be called through other functions (pas de bourrinage svp les enfants, on veut pas de None ici)
    """
    prog:list = getProg(stat,gameState) #fetches progress from above fx
    nbPlus:int = 0 #legacy name, bar used to print "+" for filled and "-" for empty, looks better now. This is just an init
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

def padding(text:str,width:int)->str: #this thing is basically the single reason why I hate 
    """

    Args:
        text (str): _description_
        width (int): _description_

    Returns:
        str: _description_
    """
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
            numbers = padding(numbers,7)
        numbers += " level " + str(gameState["level"])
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
