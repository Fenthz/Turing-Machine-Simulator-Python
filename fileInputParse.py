#ideally, this file takes the txt file from fileReader.py and then it gets parsed here
#Afterwards, this sends the parsed commands to the commandList.py for execution
#Avoid executing anything in this file
import re

LABEL_RE = re.compile(r"[A-Za-z][A-Za-z0-9_]*")

class ProgramError(ValueError):
    """Validation error tied to a line in the .txt file."""
    def __init__(self, line_no: int, message: str):
        super().__init__(f"Line {line_no}: {message}")
        self.line_no = line_no

def parse_program(content: str) -> tuple[list[tuple], list[int]]:
    program = []
    line_numbers = []

    for line_no, raw in enumerate(content.splitlines(), start=1):
        command = raw.split()
        if not command:                 # blank line
            continue

        label = None
        if command[0].endswith(":"):
            label = command[0][:-1]
            if not LABEL_RE.fullmatch(label):
                raise ProgramError(line_no, f"malformed label '{label}' (must match [A-Za-z][A-Za-z0-9_]*)")
            command = command[1:]
            if not command:
                raise ProgramError(line_no, f"label '{label}' has no instruction (label-only lines are invalid)")

        program.append((label, *command))
        line_numbers.append(line_no)

    if not program:
        raise ValueError("Program is empty: no instructions found")

    return program, line_numbers

def checkBeforeExec(program: list[tuple], line_numbers: list[int]) -> dict:
    labels = {}
    for i, line in enumerate(program):
        if line[0] is not None:
            if line[0] in labels:
                first = line_numbers[labels[line[0]]]
                raise ProgramError(line_numbers[i], f"duplicate label '{line[0]}' (first defined on line {first})")
            labels[line[0]] = i

    for i, line in enumerate(program):
        n = line_numbers[i]               # source line for error messages
        argCount = len(line) - 2          # line = (label, COMMAND, *args)

        match line[1]:
            case "RIGHT" | "LEFT" | "HALT":
                if argCount != 0:
                    raise ProgramError(n, f"{line[1]} takes no arguments, got {argCount}")
            case "WRITE":
                if argCount != 1:
                    raise ProgramError(n, f"WRITE expects 1 argument, got {argCount}")
                if len(line[2]) != 1:
                    raise ProgramError(n, f"WRITE symbol must be a single character -> '{line[2]}'")
            case "IF":
                if argCount != 3:
                    raise ProgramError(n, f"IF expects: IF <symbol> GOTO <label>, got {argCount} argument(s)")
                if len(line[2]) != 1:
                    raise ProgramError(n, f"IF condition must be a single character -> '{line[2]}'")
                if line[3] != "GOTO":
                    raise ProgramError(n, f"expected GOTO after IF condition, got '{line[3]}'")
                if line[4] not in labels:
                    raise ProgramError(n, f"undefined label '{line[4]}'")
            case "GOTO":
                if argCount != 1:
                    raise ProgramError(n, f"GOTO expects 1 argument, got {argCount}")
                if line[2] not in labels:
                    raise ProgramError(n, f"undefined label '{line[2]}'")
            case _:
                raise ProgramError(n, f"unknown command '{line[1]}' (commands must be uppercase: RIGHT, LEFT, WRITE, IF, GOTO, HALT)")

    return labels



# print(parse_program(read_text_file()))
