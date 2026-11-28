#need a storage for the text-file commands <-input 1
#need a storage for the input commands that connects to the text-file commands (acts as an input to the text-file command) <-input 2

from fileReader import read_text_file
from fileInputParse import parse_program, checkBeforeExec
from commandList import execute_program
import sys

content = read_text_file()
if not content.strip():
    print("Program file is missing or empty.")
    sys.exit(1)

try:
    program, line_numbers = parse_program(content)
    checkBeforeExec(program, line_numbers)
except ValueError as e:          # ProgramError is a ValueError, so this catches both
    print(f"Validation error: {e}")
    sys.exit(1)      

tape_input = input("Enter initial tape (e.g. 0010): ").strip()
tape = list(tape_input) if tape_input else ["_"]
stepLimit = int(input("Enter stepLimit: ").strip())

run_steps, reset, get_status = execute_program(program, tape, stepLimit)

while True:
    choice = input("Press [s] Step, [r] Run, [x] Reset, [q] Quit: ").strip().lower()
    print(50* "=")
    status, is_halted, stepCount, stepLimit = get_status()

    if choice == "x":
        reset()

    elif choice == "s":
        if status in ("HALTED", "LIMIT REACHED", "ERROR") or is_halted:
            print(f"Status is {status}. Reset first.")
            continue
        if stepCount >= stepLimit:
            print("Status: LIMIT REACHED")
            continue
        # Execute 1 instruction using your existing match block
        run_steps(max_steps=1)

    elif choice == "r":
        if status in ("HALTED", "LIMIT REACHED", "ERROR") or is_halted:
            print(f"Status is {status}. Reset first.")
            continue
        # Execute until HALT, error, or stepLimit
        run_steps(max_steps=None)

    elif choice == "q":
        break



#lineCounter = 0
#for lineCounter, person in enumerate(myTuple):
  #print(lineCounter, person)