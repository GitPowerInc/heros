from time import sleep

def printText(text:str)->None:
    for char in text:
        print(char, end="", flush=True)
        sleep(0.02)

def display(text:str)->None:
    printText(text)
    input()

def pause() -> None:
    input()

def getAnswer(text: str) -> str:
    printText(text)
    return input("\n> ")


def choices(choiceList:list,outputs:list)->int:
    res:int=0 #int from the start = good practice for handling specific cases
    while res == 0:    
        strChoices:str=""
        for i in range(len(choiceList)):
            if i != 0:
                strChoices += "     "
            strChoices += str(i+1) + " - " + str(choiceList[i])
        printText(strChoices)
        userChoice = input("\n> ")
        for i in range(len(choiceList)):
            if userChoice == str(i+1):
                res=i+1
        if res == 0:
            display("Invalid choice.")
        else:
            display(outputs[res])
    return res
