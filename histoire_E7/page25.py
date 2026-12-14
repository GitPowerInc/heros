from OUTILS.display import *

def page25(gameState: dict) -> int:
    res: int = 27                  # par défaut : cas non prévu

    display("The shadow starts glowing, and hovers into the air.")
    display("Uhm.. I think you might be hallucinating, sir.")
    display("Well, anyway. The now-visible-squandering-squirrel slowly fades away, leaving only a sparkly trail in its place. A sign of luck, perhaps.")

    gameState["magicDefense"]+=15
    gameState["dodge"]+=0.1

    display(f"You gain 10 dodge points and 15 magic defense.")
    display("Time to get back on track!")

    return res