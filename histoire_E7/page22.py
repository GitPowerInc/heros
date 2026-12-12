from OUTILS.display import *

def page22(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    #ascii_landscape2()

    display("At corner of your eye, a shadow appears to swiftly pass by. What will you do?")
    i=getChoices(["Follow it.", "Do nothing. It was prolly a hallucination anyway."])

    
    return res