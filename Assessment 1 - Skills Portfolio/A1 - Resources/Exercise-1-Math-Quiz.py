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
