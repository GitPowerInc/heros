from time import sleep
speed:float=0.0

def printText(text:str)->None:
    """Prints a text by printing its letters one by one.

    Args:
        text (str): The text to be printed.
    """    
    pacing:float = speed
    if len(text)>0:
        pacing = min(pacing, 1/len(text)) #sets speed at the min between normal faster long text speed
    for char in text:
        print(char, end="", flush=True)
        sleep(pacing)
        if char=="." or char=="!" or char=="?": # add pauses after punctuation
            sleep(speed/3)
        elif char=="," or char==";":
            sleep(speed/5)

def display(text:str)->str:
    """Prints a text by printing its letters one by one and waits for the user to press enter to continue.

    Args:
        text (str): The text to be printed.
    """    
    printText(text)
    return pause()

def pause() -> None:
    """Makes a pause where the user need to press enter.
    This function was made for more clarity.
    """    
    input()

def getAnswer(text: str) -> str:
    """Asks something to the user and return the answer.

    Args:
        text (str): The question printed.

    Returns:
        str: The user input.
    """    
    
    printText(text+"\n")
    sleep(20*speed)
    return input("> ") #avoid skipping inputs/swallowing enters


def getChoices(choiceList:list,outputs:list, default:int = 0)->int: # modify so that it print() every 3 choices.
    """Asks something to the user, prints an answer and returns which option the user chose. 

    Args:
        choiceList (list): The list of the different choices, stored as strings
        outputs (list): The different prints possible corresponding to each possibility
        default (int): The default choice, in case the user enters an incorrect input

    Returns:
        int: The index of the choice the user made.
    """    
    res:int=-1 #int from the start = good practice for handling specific cases
    strChoices:str=""
    for i in range(len(choiceList)):
        if i != 0:
            strChoices += "     "
        strChoices += str(i+1) + " - " + str(choiceList[i])

    while res == -1:
        res = default
        userChoice = getAnswer(strChoices)
        
        for i in range(len(choiceList)):
            if userChoice == str(i+1):
                res=i
        if res == -1:
            printText("Invalid choice.\n")
        else:
            printText(outputs[res])
            if outputs[res] != "":
                print()
    return res
