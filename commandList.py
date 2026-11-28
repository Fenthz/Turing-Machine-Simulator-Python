#This file will compare the COMMANDS from the input, this does NOT parse,
#it should ONLY execute the commands and (MAYBE) VERIFY the validity of commands.

# program = [
#     ('start', 'IF', '0', 'GOTO', 'write'),
#     (None, 'RIGHT'),
#     (None, 'WRITE', '1'),
#     (None, 'HALT')
# ]

def execute_program(program: list[tuple], tape: list) -> None:

    tapePointerPosition = 0 #THE POINTER IMPORTANTTTTTTTTTTT
    position = 0        
    is_halted = False   #Halt Checker

    labels = {} #Turns the list tuples made in fileInputParse.py into a dictionary, with the label as the key and the index of the tuple as the value. This allows for easy access to the index of a label when executing GOTO commands.
    for index, line in enumerate(program): 
        if line[0] is not None:
            labels[line[0]] = index


#Command execution
    while position < len(program) and not is_halted:

        line = program[position]

        match line[1]:

            case "RIGHT":
                if tapePointerPosition >= len(tape) - 1:
                    print("End of tape reached")
                    break

                tapePointerPosition += 1

                #This expands the tape to the right, has a limit of 999
                if tapePointerPosition >= len(tape) and len(tape) < 999: 
                    tape.append("_")
                
                print(tape[tapePointerPosition])

            case "LEFT":
                if tapePointerPosition == 0:
                    print("Negative tape is not allowed")
                    break

                tapePointerPosition -= 1
                print(tape[tapePointerPosition])

            case "WRITE":
                tape[tapePointerPosition] = line[2]

            case "IF":

                condition = line[2]    #label, condition, GOTO, destination label
                destination = line[4]  #[2] = condition, [4] = destination label

                if line[3] != "GOTO":
                    print("Expected GOTO after IF condition")
                    break

                match condition:
                    case "0":
                        if tape[tapePointerPosition] == "0":
                            position = labels[destination]
                            continue

                    case "1":
                        if tape[tapePointerPosition] == "1":
                            position = labels[destination]
                            continue

                    case "_":
                        if tape[tapePointerPosition] == "_":
                            position = labels[destination]
                            continue

                    case _:
                        # The commented code below allows acceptance of any character next to the IF command
                        # if tape[tapePointerPosition] == any: 
                        #     position = labels[destination]
                        #     continue
                        raise ValueError(f"Invalid IF condition -> '{condition}'") 

            case "GOTO":
                destination = line[2]
                #Checks if the label exists during runtime...
                if line[2] not in labels:
                    raise ValueError(f"Label not found -> '{destination}'")
                position = labels[destination]
                continue

            case "HALT":
                print("Program Halted")
                is_halted = True
                continue

            case _: 
                raise ValueError(f"Unknown command -> '{line[1]}'")
                
        position += 1

    print("Final Tape:", tape)
    print("Current Pointer Index:", tapePointerPosition)
