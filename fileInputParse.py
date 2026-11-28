#ideally, this file takes the txt file from fileReader.py and then it gets parsed here
#Afterwards, this sends the parsed commands to the commandList.py for execution
#Avoid executing anything in this file
from fileReader import read_text_file

def parse_program(content: str) -> list:
    program = []

    for line in content.splitlines(): #Goes through each line, looks for a string before a ":", and then splits the line into a label and command. If there is no label, it sets the label to None. It then splits the command into a list of words and appends a tuple of (label, *command) to the program list.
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
        if commandName == "RIGHT" or commandName == "LEFT" or commandName == "IF" or commandName == "GOTO" or commandName == "HALT":
            pass
        else:
            raise ValueError(f"Unknown command: -> {commandName}" + " <- must be UPPERCASE or follow the valid commands.")
            
    return program

# print(parse_program(read_text_file()))
