sampleDict = {
    0: "A",
    1: "B",
    2: "C",
    3: "D",
    4: "E",
    5: None
}

#This file will compare the COMMANDS from the input, this does NOT parse,
#it should ONLY execute the commands and (MAYBE) VERIFY the validity of commands.


tapeIndexNumber = 0 
tapePointer = 0     #THE POINTER IMPORTANTTTTTTTTTTT
is_halted = False   #Halt Checker

def check_command_name(command_name):
    global tapePointer, is_halted
    match command_name:
        case "RIGHT":
            if tapePointer >= len(sampleDict) - 1:
                print("Error: End of tape reached")
                return
            tapePointer += 1  #Updates and saves the pointer, TAPE
            print(sampleDict[tapePointer])  #Uses [ ] brackets
            
        case "LEFT": 
            if tapePointer == 0:
                print("Error: Negative tape is not allowed")
                return
            tapePointer -= 1  #Updates and saves the pointer
            print(sampleDict[tapePointer])

        case "WRITE":
            return

        case "IF": #Check the value after IF, then call call GOTO, check label next to GOTO
            return

        case "GOTO":
            return

        case "HALT": #if command is HALT, set bool is_halted -> true, then halt everything, return also the number of steps
            print("Program Halted")
            is_halted = True
            return 

#Testing the pointer persistence
check_command_name("RIGHT")
check_command_name("RIGHT") 
check_command_name("LEFT") 
print("Current Pointer Index:", tapePointer)
check_command_name("HALT")
print(is_halted)
print("END")
