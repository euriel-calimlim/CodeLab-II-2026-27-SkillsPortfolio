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

    joke = random.choice(jokes)
    # keep picking until it's different from the last joke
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
    # show the punchline followed by a reaction
    l_punch.configure(
        text=current["joke"][1] + "\n\nHAHAHA!! "
    )

    punchBtn.configure(state=DISABLED)

    laughLabel.place(relx=0.98, rely=0.5, anchor=E)


jokes = loadJokes()

#Main window
root = Tk()
root.title("Alexa Tell Me a Joke")
root.geometry("700x640")
root.minsize(680, 620)
root.config(bg="#264653")

#One frame holds everything, and place() keeps it centred even when maximised
main = Frame(root, bg="#264653")
main.place(relx=0.5, rely=0.5, anchor=CENTER)

Label(main, text="Alexas' Standup Comedy Show!", bg="#264653", fg="#f4f1de", font=(TITLE_FONT, 30, "bold")).grid(row=0, column=0, columnspan=2)
Label(main, text="Your personal joke assistant!", bg="#264653", fg="#a8c3c4", font=(BODY_FONT, 13)).grid(row=1, column=0, columnspan=2)

#The joke box has a fixed width and height. The labels inside use place(),which doesn't resize the Frame, so the box stays the same size for every joke
box = Frame(main, width=600, height=300, bg="#fdfbf5", highlightbackground="#1b3340", highlightthickness=2)
box.grid(row=2, column=0, columnspan=2, pady=20)

l_setup = Label(box, text="Joke loading... Press the Joke button!", bg="#fdfbf5", fg="#8a9a9f",
                font=(TITLE_FONT, 15, "bold"), wraplength=330, justify=LEFT)
l_setup.place(relx=0.03, rely=0.06, anchor=NW)
l_punch = Label(box, text="", bg="#fdfbf5", fg="#e76f51", font=(TITLE_FONT, 15, "bold italic"),
                wraplength=330, justify=LEFT)
l_punch.place(relx=0.03, rely=0.5, anchor=NW)

#If it can't be loaded, text is shown instead and the error is printed to the terminal
try:
    laughPic = PhotoImage(file=os.path.join(folder, "haha.png"))
    laughLabel = Label(box, image=laughPic, bg="#fdfbf5")
except TclError as error:
    print("Image problem:", error)
    laughLabel = Label(box, text="HA HA HA!", bg="#fdfbf5", fg="#e76f51", font=(TITLE_FONT, 20, "bold"))

#Buttons
Button(main, text="Alexa tell me a Joke", bg="#e76f51", fg="white", activebackground="#d4583a",
       activeforeground="white", relief="flat", cursor="hand2", font=(BODY_FONT, 14, "bold"),
       pady=6, command=tellJoke).grid(row=3, column=0, columnspan=2, sticky="we", pady=(0, 10))

#These two start disabled (greyed out) and are switched on where its able to be clickable once a joke is showing 
punchBtn = Button(main, text="Show Punchline", bg="#f4f1de", fg="#264653", activebackground="#e3dfc8",
                  activeforeground="#264653", disabledforeground="#9aa8a6", relief="flat", cursor="hand2",
                  font=(BODY_FONT, 13, "bold"), pady=5, state=DISABLED, command=showPunchline)
punchBtn.grid(row=4, column=0, sticky="we", padx=(0, 5))

nextBtn = Button(main, text="Next Joke", bg="#f4f1de", fg="#264653", activebackground="#e3dfc8",
                 activeforeground="#264653", disabledforeground="#9aa8a6", relief="flat", cursor="hand2",
                 font=(BODY_FONT, 13, "bold"), pady=5, state=DISABLED, command=tellJoke)
nextBtn.grid(row=4, column=1, sticky="we", padx=(5, 0))

Button(main, text="Quit", bg="#1b3340", fg="#f4f1de", activebackground="#12252f",
       activeforeground="#f4f1de", relief="flat", cursor="hand2", font=(BODY_FONT, 13, "bold"),
       pady=5, command=root.destroy).grid(row=5, column=0, columnspan=2, sticky="we", pady=(10, 0))

l_count = Label(main, text="Jokes told: 0", bg="#264653", fg="#a8c3c4", font=(BODY_FONT, 12))
l_count.grid(row=6, column=0, columnspan=2, pady=(12, 0))

#Uniform makes both columns the same width, so the two joke buttons match and are neatly arranged.
main.columnconfigure(0, weight=1, uniform="same")
main.columnconfigure(1, weight=1, uniform="same")

root.mainloop()

