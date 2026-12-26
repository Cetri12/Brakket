#Brakket Mini coding language
#v1.0 built 12/26/2026 from scratch. 
Python = [] #Holds finished python code
LNUM = 0 #Line number
from pathlib import Path

def execute(path):
    global Python
    global LNUM
    LNUM = 0

    with open(path, "r") as code:
        lines = code.readlines()

    
    for line in lines:
        LNUM += 1
        cleanline = line.split()

        #determining the type of line
        if (len(cleanline[0]) != 3 or not cleanline[0][0] == "[" or not cleanline[0][2] == "]") and cleanline[0] != "$$":
            print()
            print(f"Brakket Error: Invalid Line tag on line {LNUM}")
            print()
            print(line)
            print("^" * len(line))
            print()
            return


        if cleanline[0] == "[p]":
            linetype = "py"
            ins = " ".join(cleanline[1:len(cleanline)])
            Python.append(ins)

        elif cleanline[0] == "[o]":
            linetype = "o"
            ins = " ".join(cleanline[1:len(cleanline)])
            ins = "print(" + ins + ")"
            Python.append(ins)

        elif cleanline[0] == "$$":
            linetype = "$$"
            cleanline[0] = "#"
            ins = "".join(cleanline)
            Python.append(ins)

        del cleanline[0] #Clears out the braket tag
    exec("\n".join(Python))
    return