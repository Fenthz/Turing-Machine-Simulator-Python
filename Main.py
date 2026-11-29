#need a storage for the text-file commands <-input 1
#need a storage for the input commands that connects to the text-file commands (acts as an input to the text-file command) <-input 2

from fileReader import read_text_file
from fileInputParse import parse_program, checkBeforeExec
from commandList import execute_program
import sys, re

DEFAULT_STEP_LIMIT = 10000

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

def ask_tape() -> list:
    while True:
        tape_input = input("Enter initial tape (e.g. 0010, just press Enter for empty): ")
        if any(ch.isspace() for ch in tape_input):
            print("Invalid tape: whitespace is not allowed (use _ for a blank cell).")
            continue
        return list(tape_input) if tape_input else ["_"]

def ask_step_limit() -> int:
    while True:
        text = input(f"Enter step limit (just press Enter for {DEFAULT_STEP_LIMIT}): ").strip()
        if text == "":
            return DEFAULT_STEP_LIMIT
        if not re.fullmatch(r"[0-9]+", text) or int(text) <= 0:
            print("Invalid step limit: must be a positive integer (e.g. 10000).")
            continue
        return int(text)
    
tape = ask_tape()
stepLimit = ask_step_limit()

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