#ideally, this file takes the txt file from fileReader.py and then it gets parsed here
#Afterwards, this sends the parsed commands to the commandList.py for execution
#Avoid executing anything in this file
from fileReader import read_text_file

def parse_program(content: str) -> list:
    program = []

    for line in content.splitlines(): #Goes through each line, looks for a string before a ":", and then splits the line into a label and command. If there is no label, it sets the label to None. It then splits the command into a list of words and appends a tuple of (label, *command) to the program list.
        if not line.strip():
            continue
        
        if ":" in line: #This block checks for :
            label, command = line.split(":", 1) #split the label from the command -> label : command
            label = label.strip()

            if not command:
                raise ValueError(f"Error: Command is empty @ label -> {label}")

            if label == "": #If an : exists, check if label is empty or not, if empty set to None in tuple
                label = None

        else:
            label = None
            command = line

        command = command.split() #Split the command into a list of words -> IF, _
        if not command: # Error handling for LABEL only lines (e.g., "LABEL:")
            raise ValueError(f"Command is empty @ label -> {label}:")

        program.append((label, *command)) #tuple

    #This handles non-valid command names, and lowercase commands. Can check for lowercase first but for now its fine like this.
    for storedCommand in program:
        commandName =  storedCommand[1]
        if commandName == "RIGHT" or commandName == "LEFT" or commandName == "IF" or commandName == "GOTO" or commandName == "HALT" or commandName == "WRITE":
            pass
        else:
            raise ValueError(f"Unknown command: -> {commandName}" + " <- must be UPPERCASE or follow the valid commands.")
            
    return program

def checkBeforeExec(program: list):
    
    tempLabels = {} #Turns the list tuples made in fileInputParse.py into a dictionary, with the label as the key and the index of the tuple as the value. This allows for easy access to the index of a label when executing GOTO commands.
    for index, line in enumerate(program): 
        if line[0] is not None:
            if line[0] in tempLabels:
                raise ValueError(f"Duplicate labels not allowed -> '{line[0]}'")
            tempLabels[line[0]] = index

    i = 0
    while i < len(program): #Goes through each line of the program
        line = program[i]

        if len(line) > 5:  # Checks if the line exceeds allowed command amount.
            raise ValueError(f"Invalid format, expected 5 or fewer elements -> {line}")
        
        match line[1]:
            case "WRITE":
                if len(line[2]) != 1:
                    raise ValueError(f"WRITE symbol must be a single character -> '{line[2]}'")
            case "IF":
                if line[4] not in tempLabels:
                    raise ValueError(f"Label not found -> '{line[4]}'")
                # if line[2] not in ["0", "1", "_"]:  #This disallowed any other non-binary or non-empty char from being inputted
                #     raise ValueError(f"Invalid IF condition -> '{line[2]}'") #remember -> (label, COMMAND (IF), CONDITION, command, label)
                if len(line[2]) != 1: #If symbol is more than 1, error
                    raise ValueError(f"IF condition must be a single character -> '{line[2]}'")
            case "GOTO":
                if line[2] not in tempLabels:
                    raise ValueError(f"Label not found -> '{line[2]}'")
            case _:
                pass



        i += 1



# print(parse_program(read_text_file()))
