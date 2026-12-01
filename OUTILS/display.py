from time import sleep

def display(text:str)->None:
    for char in text:
        print(char, end="", flush=True)
        sleep(0.03)
    input()

def choices(choiceList:list,outputs:list)->int:
    res=None
    while res == None:    
        for i in range(len(choiceList)):
            display({i+1} + " - " + {choiceList[i]}, end="   ")
        print()
        userChoice = input("")
        for i in range(len(choiceList)):
            if userChoice == str(i+1):
                res=i
        if res == None:
            display("Invalid choice.")
        else:
            display(outputs[res])
    return res
