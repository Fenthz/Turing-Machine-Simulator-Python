program = [
    ('start', 'IF', '0', 'GOTO', 'write'),
    (None, 'RIGHT'),
    (None, 'WRITE', '1'),
    (None, 'HALT')
]

#This file will compare the COMMANDS from the input, this does NOT parse,
#it should ONLY execute the commands and (MAYBE) VERIFY the validity of commands.
def execute_program(program: list[tuple], tape: list) -> None:

    tapePointerPosition = 0
    position = 0        #THE POINTER IMPORTANTTTTTTTTTTT
    is_halted = False   #Halt Checker

    labels = {} #Turns the list tuples made in fileInputParse.py into a dictionary, with the label as the key and the index of the tuple as the value. This allows for easy access to the index of a label when executing GOTO commands.
    for index, line in enumerate(program): 
        if line[0] is not None:
            labels[line[0]] = index

    match command_name:
        case "RIGHT":
            if tapePointerPosition >= len(sampleDict) - 1:
                print("Error: End of tape reached")
                return
            tapePointerPosition += 1  #Updates and saves the pointer, TAPE
            print(sampleDict[tapePointerPosition])  #Uses [ ] brackets
            
        case "LEFT": 
            if tapePointerPosition == 0:
                print("Error: Negative tape is not allowed")
                return
            tapePointerPosition -= 1  #Updates and saves the pointer
            print(sampleDict[tapePointerPosition])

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
print("Current Pointer Index:", tapePointerPosition)
check_command_name("HALT")
print(is_halted)
print("END")
