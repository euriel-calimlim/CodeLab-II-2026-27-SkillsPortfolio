from tkinter import *
from tkinter import messagebox
import random

#Creating variables for colors to be used for this UI.
BG = "#e1ba60"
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
   #changed to make it 4 digits.
    else:
        return random.randint(1000, 9999)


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
    
#Check whether the user's answer is correct,users get up to two attempts per question
def isCorrect(event=None):
    try:
        user = int(e.get())
    except ValueError:
        l_msg.configure(
            text="Please type a whole number",
            fg=BAD
        )
        return

    #Calculates the correct answer
    answer = (
        game["n1"] + game["n2"]
        if game["op"] == "+"
        else game["n1"] - game["n2"]
    )

    if user == answer:

        # Award points based on attempt number. 10 for 1st attempt 5 for 2nd.
        if game["tries"] == 1:
            game["score"] += 10
            msg = "Correct! +10 points"
        else:
            game["score"] += 5
            msg = "Correct! +5 points"

        colour = GOOD 

    elif game["tries"] == 1:

        game["tries"] = 2
        e.delete(0, END)

        l_msg.configure(
            text="Not quite. Please try again for 5 points",
            fg=BAD
        )
        return

    else:
        msg = f"Incorrect again. The answer was {answer}"
        colour = BAD

    #Moves to the next question or else it show results after the tenth question.
    if game["q"] < 10:
        displayProblem(msg, colour)
    else:
        displayResults()


# Calculate the user's grade and display results
def displayResults():

    score = game["score"]

    if score >= 90:
        rank = "A+"
        comment = "Excellent!"
    elif score >= 80:
        rank = "A"
        comment = "Great job!"
    elif score >= 70:
        rank = "B"
        comment = "Well done!"
    elif score >= 60:
        rank = "C"
        comment = "Not bad, keep going!"
    elif score >= 50:
        rank = "D"
        comment = "Keep practicing!"
    else:
        rank = "F"
        comment = "Don't give up, try again!"

    l_rank.configure(text=rank)
    l_final.configure(text=f"You scored {score} / 100")
    l_comment.configure(text=comment)

    show(result)


# Main Window
root = Tk()
root.title("Maths Quiz")
root.geometry("480x520")
root.minsize(460, 500)
root.config(bg=BG)

#Create three screens using frames
menu = Frame(
    root, bg=CARD, padx=40, pady=30,
    highlightbackground=LINE, highlightthickness=1
)

quiz = Frame(
    root, bg=CARD, padx=40, pady=30,
    highlightbackground=LINE, highlightthickness=1
)

result = Frame(
    root, bg=CARD, padx=40, pady=30,
    highlightbackground=LINE, highlightthickness=1
)

# Main title
#Menu Screen
Label(
    menu,
    text="Maths Quiz",
    bg=CARD,
    fg=TEXT,
    font=(FONT, 28, "bold")
).grid(row=0, pady=5)

Label(
    menu,
    text="10 questions. Please choose a difficulty.",
    bg=CARD, fg=GREY,
    font=(FONT, 11)
).grid(row=1, pady=10)

Button(
    menu, text="Easy",
    width=22, bg=GREEN, fg="white",
    relief="flat", cursor="hand2",
    font=(FONT, 12, "bold"),
    command=easy
).grid(row=2, pady=6)

Button(
    menu, text="Moderate",
    width=22, bg=AMBER, fg="white",
    relief="flat", cursor="hand2",
    font=(FONT, 12, "bold"),
    command=moderate
).grid(row=3, pady=6)

Button(
    menu, text="Advanced",
    width=22, bg=ROSE, fg="white",
    relief="flat", cursor="hand2",
    font=(FONT, 12, "bold"),
    command=advanced
).grid(row=4, pady=6)

Label(
    menu,
    text="*Each correct answer contains 10 points.You get a second try after a wrong attempt, however it only contains 5 points. ",
    bg=CARD, fg=GREY,
    font=(FONT, 7)
).grid(row=5, pady=15)


#Quiz Screen
l_level = Label(quiz, bg=CARD, font=(FONT, 12, "bold"))
l_level.grid(row=0)

l_q = Label(quiz, bg=CARD, fg=GREY, font=(FONT, 11))
l_q.grid(row=1)

l_prob = Label(
    quiz,
    bg=CARD,
    fg=TEXT,
    font=(FONT, 40, "bold")
)
l_prob.grid(row=2, pady=15)

e = Entry(
    quiz,
    font=(FONT, 22),
    width=8,
    justify="center",
    bg="white",
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat",
    highlightthickness=2,
    highlightbackground=LINE,
    highlightcolor=ACCENT
)

e.grid(row=3, ipady=5)
# Allow Enter key to submit the answer. more user friendly and accesible.
e.bind("<Return>", isCorrect)

#Label used to display feedback messages.
l_msg = Label(
    quiz,
    bg=CARD,
    fg=TEXT,
    height=2,
    font=(FONT, 11, "bold")
)
l_msg.grid(row=4, pady=5)

Button(
    quiz,
    text="Submit",
    width=22,
    bg=ACCENT,
    fg="white",
    relief="flat",
    cursor="hand2",
    font=(FONT, 12, "bold"),
    command=isCorrect
).grid(row=5, pady=4)

#Returns to difficulty screen during the quiz if user quits.
Button(
    quiz,
    text="← Main Menu",
    width=22,
    bg=GREY,
    fg="white",
    relief="flat",
    cursor="hand2",
    font=(FONT, 12, "bold"),
    command=returnMenu
).grid(row=6, pady=4)

l_score = Label(
    quiz,
    bg=CARD,
    fg=GREY,
    font=(FONT, 12, "bold")
)
l_score.grid(row=7, pady=10)

#Results Screen
Label(
    result,
    text="Quiz Complete",
    bg=CARD,
    fg=GREY,
    font=(FONT, 14)
).grid(row=0)

l_rank = Label(
    result,
    bg=CARD,
    fg=AMBER,
    font=(FONT, 60, "bold")
)
l_rank.grid(row=1)

l_final = Label(
    result,
    bg=CARD,
    fg=TEXT,
    font=(FONT, 16, "bold")
)
l_final.grid(row=2)

l_comment = Label(
    result,
    bg=CARD,
    fg=GREY,
    font=(FONT, 11)
)
l_comment.grid(row=3, pady=10)

Button(
    result,
    text="Play Again",
    width=22,
    bg=ACCENT,
    fg="white",
    relief="flat",
    cursor="hand2",
    font=(FONT, 12, "bold"),
    command=displayMenu
).grid(row=4, pady=6)

Button(
    result,
    text="Quit",
    width=22,
    bg=BAD,
    fg="white",
    relief="flat",
    cursor="hand2",
    font=(FONT, 12, "bold"),
    command=root.destroy
).grid(row=5, pady=6)

#Starts the program on the difficulty menu/ the main menu.
displayMenu()
root.mainloop()
