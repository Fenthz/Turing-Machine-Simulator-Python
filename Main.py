#need a storage for the text-file commands <-input 1
#need a storage for the input commands that connects to the text-file commands (acts as an input to the text-file command) <-input 2

from fileReader import read_text_file
from fileInputParse import parse_program
from commandList import execute_program


def main():

    #STEP 1: Read the text file
    content = read_text_file()

    if not content.strip():
        print("Error: Program file is empty.")
        return

    #STEP 2: Parse the text into tuples
    program = parse_program(content)

    print("\nParsed Program:")
    print(program)

    #STEP 3: Initialize the Turing tape
    tape = ["1", "0", "_", "_", "_"]

    #STEP 4: Execute the parsed program
    print("\nStarting Execution...")
    execute_program(program, tape)


if __name__ == "__main__":
    main()




#lineCounter = 0
#for lineCounter, person in enumerate(myTuple):
  #print(lineCounter, person)