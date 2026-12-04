# Turing-Machine-Simulator-Python

LANGUAGE AND VERSION

&#x20; Python 3.10 or newer (the validator uses match/case, added in 3.10).

&#x20; Check with:  python --version



OFFLINE DEPENDENCIES

&#x20; None. Standard library only. No pip install, no network access needed.



SETUP

&#x20; 1. Put Main.py, fileReader.py, fileInputParse.py and commandList.py in one folder.

&#x20; 2. Put program .txt files anywhere; type their path when asked.



RUN

&#x20; python Main.py            (Windows: py Main.py)



CONTROLS   \[CONFIRM these match the menu in Main.py]

&#x20; Load     read a program .txt file, then enter the input tape and step limit

&#x20; Step     execute exactly one instruction

&#x20; Run      execute until HALT, the end of the program, or the step limit

&#x20; Reset    restore the original input tape, head 0, step count 0

&#x20; Quit     exit



FILE FORMAT (program .txt)

&#x20; One command per line. Blank lines are ignored.

&#x20; A line may start with a label:  name:   followed by a command.



&#x20;   WRITE s        write symbol s in the current cell

&#x20;   LEFT           move head left (stays at cell 0 if already there)

&#x20;   RIGHT          move head right (tape grows to the right as needed)

&#x20;   IF s GOTO lbl  if the current cell equals s, continue at label lbl

&#x20;   GOTO lbl       continue at label lbl

&#x20;   HALT           stop



&#x20; A symbol s is exactly one non-whitespace character. '\_' means blank.

&#x20; Symbols and labels are case-sensitive (a and A differ).



INPUT FORMAT

&#x20; Input tape: a string of symbols with no whitespace, e.g. 101 or abC#.

&#x20; Empty input is allowed and gives an all-blank tape.

&#x20; Step limit: a positive whole number (1, 2, 50 ...).



OUTCOMES

&#x20; HALTED  HALT was executed (counts as a step, even on the last allowed step)

&#x20; LIMIT   the step limit was reached before HALT

&#x20; ENDED   execution ran past the last line without HALT



KNOWN LIMITATIONS

&#x20; - The tape is unbounded to the right only; LEFT at cell 0 does nothing.

&#x20; - One-character symbols only.

&#x20; - Labels cannot be on a line by themselves; they must precede a command.

&#x20; - The step limit stops long or infinite programs; no other timeout exists.

&#x20; - Very large step limits just take as long as the program needs.

&#x20; - File reader adds .txt, so if you want to read sub-folders, type out the folders name too



TESTING

&#x20; Same folder...

