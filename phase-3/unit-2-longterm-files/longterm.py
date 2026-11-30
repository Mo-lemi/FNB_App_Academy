import json

# The name of the text file you must create. Do not change it -
# the marker looks for this exact filename.
OUTFILE = "calculations.txt"


def saveJsonFile():
    try:
        with open('newZooAnimals.json', 'w') as NZA:
            toStore = [
                {
                    "name": "bob",
                    "age": 20,
                    "species": "crocodile"
                },
                {
                    "name": "susan",
                    "age": 10,
                    "species": "pigeon"
                }
            ]
            json.dump(toStore, NZA)
    except FileNotFoundError as Fnf:
        print(f"Could not find file {Fnf.filename}")


def saveTextFile(multiple, valueArray, value2):
    # TODO 1: multiply 'multiple' by every value, then divide by value2
    if value2 == 0:
        print("Cannot divide by zero - nothing was written to the file.")
        return

    result = multiple
    for v in valueArray:
        result *= v
    result = result / value2

    # TODO 2: write the multiple, the values and the answer to OUTFILE
    try:
        with open(OUTFILE, 'a') as f:
            f.write(f"Multiple: {multiple}\n")
            f.write(f"Values: {', '.join(str(v) for v in valueArray)}\n")
            f.write(f"Divided by: {value2}\n")
            f.write(f"Answer: {result}\n")
    except OSError as err:
        print(f"Sorry, could not write to {OUTFILE}: {err}")


def readTextFile(filename):
    # TODO 3: read the file, with a friendly message if it is missing
    try:
        with open(filename, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Sorry, the file '{filename}' does not exist.")
        return

    # TODO 4: print each line nicely
    for line in lines:
        print(line.strip())


def demo():
    saveTextFile(5, [1, 3, 5, 7], 0)

    # TODO 5: call with a non-zero value2 and display the file
    saveTextFile(5, [1, 3, 5, 7], 2)
    readTextFile(OUTFILE)


# =====================================================================
#  DO NOT MODIFY ANYTHING BELOW THIS LINE
#  Press Enter when you click Run to see your program's output.
# =====================================================================
import io
import os
import contextlib


def _quiet(fn, *args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        value = fn(*args)
    return buf.getvalue(), value


def _fresh():
    if os.path.exists(OUTFILE):
        os.remove(OUTFILE)


def _main():
    try:
        test = input().strip()
    except EOFError:
        test = ""

    if test in ("", "demo"):
        demo()
        return

    try:
        if test == "1":
            _fresh()
            _quiet(saveTextFile, 5, [1, 3, 5, 7], 2)
            text = open(OUTFILE).read() if os.path.exists(OUTFILE) else ""
            print("262.5" in text)

        elif test == "2":
            _fresh()
            _quiet(saveTextFile, 5, [1, 3, 5, 7], 2)
            text = open(OUTFILE).read() if os.path.exists(OUTFILE) else ""
            print(all(str(v) in text for v in (1, 3, 5, 7)))

        elif test == "3":
            out, _ = _quiet(saveTextFile, 5, [1, 3, 5, 7], 0)
            print("survived", len(out.strip()) > 0)

        elif test == "4":
            _fresh()
            _quiet(saveTextFile, 5, [1, 3, 5, 7], 2)
            out, _ = _quiet(readTextFile, OUTFILE)
            print("262.5" in out)

        elif test == "5":
            out, _ = _quiet(readTextFile, "no_such_file_12345.txt")
            print("survived", len(out.strip()) > 0)

        else:
            print("unknown test")

    except Exception as error:
        print("ERROR:", type(error).__name__)


if __name__ == "__main__":
    _main()