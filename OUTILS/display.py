from time import sleep
speed:float=0.025

def printText(text:str)->None:
    pacing:float = speed
    if len(text)>0:
        pacing = min(pacing, 0.8/len(text)) #sets speed at the min between normal faster long text speed
    for char in text:
        print(char, end="", flush=True)
        sleep(pacing)
        if pacing>0:
            if char=="." or char=="!" or char=="?": # add pauses after punctuation
                sleep(0.15)
            elif char=="," or char==";":
                sleep(0.075)

def display(text:str)->None:
    printText(text)
    input()

def pause() -> None:
    input()

def getAnswer(text: str) -> str:
    printText(text+"\n")
    sleep(0.4)
    return input("> ") #avoid skipping inputs/swallowing enters


def getChoices(choiceList:list,outputs:list)->int:
    res:int=-1 #int from the start = good practice for handling specific cases
    while res == -1:    
        strChoices:str=""
        for i in range(len(choiceList)):
            if i != 0:
                strChoices += "     "
            strChoices += str(i+1) + " - " + str(choiceList[i])
        userChoice = getAnswer(strChoices)
        
        for i in range(len(choiceList)):
            if userChoice == str(i+1):
                res=i
        if res == -1:
            display("Invalid choice.")
        else:
            display(outputs[res])
    return res
