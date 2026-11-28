#This file will compare the COMMANDS from the input, this does NOT parse,
#it should ONLY execute the commands and (MAYBE) VERIFY the validity of commands.

# program = [
#     ('start', 'IF', '0', 'GOTO', 'write'),
#     (None, 'RIGHT'),
#     (None, 'WRITE', '1'),
#     (None, 'HALT')
# ]

def execute_program(program: list[tuple], tape: list, stepLimit: int) -> None:
    if isinstance(stepLimit, bool) or not isinstance(stepLimit, int) or stepLimit <= 0:
        raise ValueError(f"stepLimit must be a positive integer -> '{stepLimit}'")

    tapePointerPosition = 0 #THE POINTER IMPORTANTTTTTTTTTTT
    position = 0        
    is_halted = False   #Halt Checker
    stepCount = 0 
    status = "RUNNING"

    labels = {} #Turns the list tuples made in fileInputParse.py into a dictionary, with the label as the key and the index of the tuple as the value. This allows for easy access to the index of a label when executing GOTO commands.
    for index, line in enumerate(program): 
        if line[0] is not None:
            labels[line[0]] = index


#Command execution
    while position < len(program) and not is_halted:
        if stepCount >= stepLimit:
            status = "LIMIT REACHED"
            break

        line = program[position]

        match line[1]:

            case "RIGHT":
                # if tapePointerPosition >= len(tape) - 1:
                #     print("End of tape reached")
                #     break
                stepCount += 1
                tapePointerPosition += 1

                # Expands the tape to the right up to 10000 cells
                if tapePointerPosition >= len(tape) and len(tape) < 10000:
                    tape.append("_")

                if tapePointerPosition >= len(tape):
                    status = "ERROR"
                    print("Final Tape:", tape)
                    print("Current Pointer Index:", tapePointerPosition)
                    print("Total Steps:", stepCount)
                    print("Status:", status)
                    raise IndexError("Tape expansion limit reached.")

                print(tape[tapePointerPosition])
                
            case "LEFT":
                stepCount += 1
                if tapePointerPosition == 0:
                    print("Negative tape is not allowed")
                    break

                tapePointerPosition -= 1
                print(tape[tapePointerPosition])

            case "WRITE":
                stepCount += 1
                tape[tapePointerPosition] = line[2]

            case "IF":
                stepCount += 1
                condition = line[2]    #label, condition, GOTO, destination label
                destination = line[4]  #[2] = condition, [4] = destination label

                if line[3] != "GOTO":
                    status = "ERROR"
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
                        status = "ERROR"
                        raise ValueError(f"Invalid IF condition -> '{condition}'") 
                    

            case "GOTO":
                stepCount += 1
                destination = line[2]
                #Checks if the label exists during runtime...
                if line[2] not in labels:
                    status = "ERROR"
                    raise ValueError(f"Label not found -> '{destination}'")
                position = labels[destination]
                continue

            case "HALT":
                stepCount += 1
                print("Program Halted")
                is_halted = True
                status = "HALTED"
                continue

            case _: 
                status = "ERROR"
                raise ValueError(f"Unknown command -> '{line[1]}'")

        position += 1
        print("Current Step:", stepCount)

    if not is_halted and status == "RUNNING":
        if position >= len(program):
            status = "ERROR"
        elif stepCount >= stepLimit:
            status = "LIMIT REACHED"

    print("Final Tape:", tape)
    print("Current Pointer Index:", tapePointerPosition)
    print("Total Steps:", stepCount)

    if status == "LIMIT REACHED":
        print("Execution stopped at stepLimit; this is a bounded cutoff, not proof of nonhalting.")

    if status == "ERROR" and position >= len(program) and not is_halted:
        raise RuntimeError("Program fell past the final instruction without executing HALT.")