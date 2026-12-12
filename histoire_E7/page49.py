from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page49(gameState: dict) -> int:
    res: int = 50                 # par défaut : cas non prévu

    getAnswer("You find a quiet room. What do you do?")
    i=getChoices(["Carry on, soldier", "?????"],["Sure buddy, carry on.", "..."])

    if i==1:
        res=50
    else:
        res=51
    
    return res