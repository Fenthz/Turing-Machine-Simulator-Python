#This file will compare the COMMANDS from the input, this does NOT parse,
#it should ONLY execute the commands and (MAYBE) VERIFY the validity of commands.

# program = [
#     ('start', 'IF', '0', 'GOTO', 'write'),
#     (None, 'RIGHT'),
#     (None, 'WRITE', '1'),
#     (None, 'HALT')
# ]

def execute_program(program: list[tuple], tape: list, stepLimit: int):
    if isinstance(stepLimit, bool) or not isinstance(stepLimit, int) or stepLimit <= 0:
        raise ValueError(f"stepLimit must be a positive integer -> '{stepLimit}'")

    initial_tape = list(tape)
    tape = list(initial_tape)
    
    tapePointerPosition = 0 #THE POINTER IMPORTANTTTTTTTTTTT
    position = 0        
    is_halted = False   #Halt Checker
    stepCount = 0 
    status = "RUNNING"

    labels = {} #Turns the list tuples made in fileInputParse.py into a dictionary, with the label as the key and the index of the tuple as the value. This allows for easy access to the index of a label when executing GOTO commands.
    for index, line in enumerate(program): 
        if line[0] is not None:
            labels[line[0]] = index

    def describe_instruction():
        if position >= len(program):
            return "(none - past the final instruction)"
        label, *rest = program[position]
        text = " ".join(rest)
        return f"{label}: {text}" if label else text

    def show_config():
        #Show every cell from 0 up to the last nonblank cell or the head,
        #whichever is further right. This never hides a nonblank cell.
        lastNonBlank = max((i for i, c in enumerate(tape) if c != "_"), default=-1)
        end = max(lastNonBlank, tapePointerPosition)

        print(50 * "=")
        print("Tape:")
        for i in range(end + 1):
            marker = "->" if i == tapePointerPosition else "  "
            print(f"{marker} [{i}] {tape[i]}")
        print("Head index:", tapePointerPosition)
        if status == "HALTED":
            print("Terminal instruction:", describe_instruction())
        else:
            print("Next instruction:", describe_instruction())
        print("Total steps:", stepCount)
        print("Status:", status)
    
    def reset():
        nonlocal tape, tapePointerPosition, position, is_halted, stepCount, status
        tape = list(initial_tape)
        tapePointerPosition = 0
        position = 0
        is_halted = False
        stepCount = 0
        status = "RUNNING"
        print(50* "=")
        print("Reset complete.")
        show_config()

    def run_steps(max_steps=None):
        nonlocal tape, tapePointerPosition, position, is_halted, stepCount, status
        steps_taken = 0

        #Command execution
        while position < len(program) and not is_halted:
            if max_steps is not None and steps_taken >= max_steps:
                break

            if stepCount >= stepLimit:
                status = "LIMIT REACHED"
                break

            line = program[position]

            match line[1]:

                case "RIGHT":
                    # if tapePointerPosition >= len(tape) - 1:
                    #     print("End of tape reached")
                    #     break
                    stepCount += 1 #since last reset
                    steps_taken += 1 #during current session
                    tapePointerPosition += 1

                    #Expands the tape to the right up to 10000 cells
                    if tapePointerPosition >= len(tape) and len(tape) < 10000:
                        tape.append("_")

                    #Not relevant
                    # if tapePointerPosition >= len(tape):
                    #     status = "ERROR"
                    #     print("Final Tape:", tape)
                    #     print("Current Pointer Index:", tapePointerPosition)
                    #     print("Total Steps:", stepCount)
                    #     print("Status:", status)
                    #     print("Error: Tape expansion limit reached.")
                    #     return
                    
                case "LEFT":
                    stepCount += 1
                    steps_taken += 1
                    tapePointerPosition = max(0, tapePointerPosition - 1) #should never reach below 0

                case "WRITE":
                    stepCount += 1
                    steps_taken += 1
                    tape[tapePointerPosition] = line[2]

                case "IF":
                    stepCount += 1
                    steps_taken += 1
                    # (label, "IF", symbol, "GOTO", target)
                    if tape[tapePointerPosition] == line[2]:   # exact, case-sensitive match
                        position = labels[line[4]]
                        continue                               # jump: skip position += 1
                    #condition false: fall through to position += 1 (next instruction)
                        
                case "GOTO":
                    stepCount += 1
                    steps_taken += 1
                    position = labels[line[2]]
                    continue

                case "HALT":
                    stepCount += 1
                    steps_taken += 1
                    is_halted = True
                    status = "HALTED"
                    break


                case _: 
                    status = "ERROR"
                    print(f"Unknown command -> '{line[1]}'")
                    break

            position += 1

        if not is_halted and status == "RUNNING":
            if position >= len(program):
                status = "ERROR"
            elif stepCount >= stepLimit:
                status = "LIMIT REACHED"

        show_config()

        if status == "LIMIT REACHED":
            print("Execution stopped at stepLimit; this is a bounded cutoff, not proof of nonhalting.")

        if status == "ERROR" and position >= len(program):
            print("Program fell past the final instruction without executing HALT.")

    def get_status():
        return status, is_halted, stepCount, stepLimit

    show_config()
    return run_steps, reset, get_status