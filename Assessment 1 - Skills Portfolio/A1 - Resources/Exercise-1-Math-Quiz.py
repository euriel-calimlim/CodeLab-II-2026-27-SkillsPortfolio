from tkinter import *
from tkinter import messagebox
import random

#Creating variables for colors to be used for this UI.
BG = "#f3efe6"
CARD = "#fffdf8"
LINE = "#e2dccd"
TEXT = "#3d4852"
GREY = "#777e86"
ACCENT = "#5b8a9a"
GREEN = "#6a9f7a"
AMBER = "#d9a35f"
ROSE = "#c9777a"
GOOD = "#0dcc33"
BAD = "#e60a0a"
FONT = "Segoe UI"

levels = ["", "Easy", "Moderate", "Advanced"]
level_colours = ["", GREEN, AMBER, ROSE]
# Stores all information about an ongoing game
game = {"score": 0,"q": 0,"tries": 1, "level": 1,"n1": 0,"n2": 0,"op": "+"}

# Generate a random number based on difficulty level
def randomInt(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(100, 999)


# Randomly choose addition or subtraction
def decideOperation():
    return random.choice(["+", "-"])


# Hide all screens and show the selected one
def show(frame):
    menu.place_forget()
    quiz.place_forget()
    result.place_forget()
    frame.place(relx=0.5, rely=0.5, anchor=CENTER)


# Return to the difficulty menu and reset score/question count
def displayMenu():
    game["score"] = 0
    game["q"] = 0
    show(menu)


#Asks/warns the user that they will be losing their quiz progress if they choose to return
def returnMenu():
    if messagebox.askyesno(
            "Return to Menu",
            "Your current progress will be lost.\nReturn to the main menu?"):
        displayMenu()


#Difficulty selection buttons
def easy():
    game["level"] = 1
    displayProblem()


def moderate():
    game["level"] = 2
    displayProblem()


def advanced():
    game["level"] = 3
    displayProblem()


#Create and display a new randomly generated maths question
def displayProblem(msg="", colour=TEXT):

    game["q"] += 1
    game["tries"] = 1

    game["n1"] = randomInt(game["level"])
    game["n2"] = randomInt(game["level"])
    game["op"] = decideOperation()

    l_level.configure(
        text=levels[game["level"]],
        fg=level_colours[game["level"]]
    )

    l_q.configure(text=f"Question {game['q']} of 10")
    l_prob.configure(
        text=f"{game['n1']} {game['op']} {game['n2']} ="
    )

    l_score.configure(text=f"Score: {game['score']}")
    l_msg.configure(text=msg, fg=colour)

    e.delete(0, END)
    e.focus()

    show(quiz)
