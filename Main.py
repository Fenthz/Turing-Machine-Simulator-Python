#need a storage for the text-file commands <-input 1
#need a storage for the input commands that connects to the text-file commands (acts as an input to the text-file command) <-input 2

from fileReader import read_text_file
from fileInputParse import parse_program
from fileInputParse import checkBeforeExec
from commandList import execute_program


def main():

    #Read the text file
    content = read_text_file()

    if not content.strip():
        print("Error: Program file is empty.")
        return

    #Parse the text into tuples
    program = parse_program(content)

    print("\nParsed Program:")
    print(program)

    #Check the program before execution
    checkBeforeExec(program)

    #Initialize the Turing tape, and get the binary input from the user
    tape_input = input("Enter binary input: ")
    tape = list(tape_input)

    #Execute the parsed program
    print("\nStarting Execution...")
    execute_program(program, tape, 10000)


if __name__ == "__main__":
    main()




#lineCounter = 0
#for lineCounter, person in enumerate(myTuple):
  #print(lineCounter, person)