def page19(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu

    print("The Corrupted Knight seems to be hors de combat. Do you want to spare him, or slay him and ensure he will not come back?")
    input("")
    print("1 - Kill   2 - Spare")
    choice: str = input("> ")

    if choice==1:
        print("You throw your weapon at him. A pool of blood emerges as you leave him.")
        #set flag killedKnight to true 
        res = 20
    elif choice==2:
        print("You decide to leave him as is. He has already endured enough as it is.")
        #set flag killedKnight to false 
        res = 20
    else:
        print("Invalid choice.")
        res = 4                  # on reste sur cette page

    return res