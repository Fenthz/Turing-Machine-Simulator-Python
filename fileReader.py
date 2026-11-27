from pathlib import Path

def read_text_file() -> str:
    text_file_name = input("Enter .txt file name (don't include .txt): ").strip()
    file_path = Path(f"{text_file_name}.txt")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        print(content)
        return content

    except FileNotFoundError:
        print("File not found.")
        return ""

read_text_file()