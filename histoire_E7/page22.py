from OUTILS.display import *

def page22(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    display("In the corner of your eye, a shadow appears to swiftly pass by, before going into what looks like a narrow tunnel. What will you do?")
    i=getChoices(["Follow it.", "Do nothing. It was prolly a hallucination anyway."],["...","..."])

    if choice==0:
        res = 23
    elif choice==1:
        res = 27
    else:
        print("Warning: unexpected choice value at page 22.")

    return res