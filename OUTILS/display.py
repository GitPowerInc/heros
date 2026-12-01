from time import sleep

def printText(text:str)->None:
    for char in text:
        print(char, end="", flush=True)
        sleep(0.03)

def display(text:str)->None:
    printText(text)
    input()

def choices(choiceList:list,outputs:list)->int:
    strChoices:str=""
    res=None
    while res == None:    
        for i in range(len(choiceList)):
            if i != 0:
                strChoices += "     "
            strChoices += str(i+1) + " - " + str(choiceList[i])
        printText(strChoices)
        userChoice = input("\n> ")
        for i in range(len(choiceList)):
            if userChoice == str(i+1):
                res=i
        if res == None:
            display("Invalid choice.")
        else:
            display(outputs[res])
    return res
