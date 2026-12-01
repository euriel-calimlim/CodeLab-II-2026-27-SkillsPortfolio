from tkinter import *
import random
import os

TITLE_FONT = "Georgia"
BODY_FONT = "Calibri"

#Finds the folder this file is saved in, so the joke file and picture are always found no matter where the program is run from
folder = os.path.dirname(os.path.abspath(__file__))

#Remembers the joke on screen(so that the punchline button knows which one to show),and displays how many jokes have been told
current = {"joke": None, "count": 0}

#A function that returns a list where every item is [setup, punchline]
def loadJokes():
    path = os.path.join(folder, "randomJokes.txt")
    found = []
    try:
        file = open(path, encoding="utf-8")
    except FileNotFoundError:
        return found
    for line in file:
        line = line.strip()
        if "?" in line:
            #Split at the first question mark only, then add the ? back to the setup
            setup, punch = line.split("?", 1)
            found.append([setup + "?", punch])
    file.close()
    return found