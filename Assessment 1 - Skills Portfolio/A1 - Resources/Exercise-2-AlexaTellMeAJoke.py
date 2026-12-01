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
#Used by both the "Alexa tell me a Joke" and "Next Joke" buttons
def tellJoke():
    if len(jokes) == 0:
        l_setup.configure(text="Could not find randomJokes.txt", fg="#b3261e")
        return
    #An if statement where it keeps picking until it's different from the last joke
    joke = random.choice(jokes)
    
    while joke == current["joke"] and len(jokes) > 1:
        joke = random.choice(jokes)
    current["joke"] = joke
    current["count"] += 1

    l_setup.configure(text=joke[0], fg="#264653")
    l_punch.configure(text="")
    l_count.configure(text="Jokes told: " + str(current["count"]))
    laughLabel.place_forget()
    punchBtn.configure(state=NORMAL)
    nextBtn.configure(state=NORMAL)


def showPunchline():
    #Shows the punchline followed by a reaction
    l_punch.configure(
        text=current["joke"][1] + "\n\nHAHAHA!! "
    )

    punchBtn.configure(state=DISABLED)

    laughLabel.place(relx=0.98, rely=0.5, anchor=E)
    
    jokes = loadJokes()