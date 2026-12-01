from tkinter import *
from tkinter import ttk            
from tkinter import messagebox      
import os

TITLE_FONT = "Georgia"
BODY_FONT = "Calibri"

#os.path.abspath(__file__) is the full location of this file, so the program always looks for studentMarks.txt next to it, whatever folder VS Code is opened in
folder = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(folder, "studentMarks.txt")

#The Add/Update popup is created inside a function, so its widgets are stored in this dictionary. That lets saveForm() read them later without using global variables
form = {"win": None, "entries": [], "student": None, "error": None}


def loadStudents():
    #Reads the file and returns a list of students. Each student is a dictionary, e.g {"code": 8439, "name": "Jake Hobbs", "marks": [10, 11, 10], "exam": 43}
    found = []
    try:
        file = open(path, encoding="utf-8-sig") #utf-8-sig removes the hidden marker Notepad can add
    except FileNotFoundError:
        return found #An empty list, the menu then shows an error message
    lines = file.read().splitlines()
    file.close()
    for line in lines[1:]: #Skip line 0, it only holds the number of students
        parts = line.split(",") #"8439,Jake Hobbs,10,11,10,43" -> 6 separate pieces
        if len(parts) == 6: #Ignores blank or broken lines
            try:
                found.append({"code": int(parts[0]), "name": parts[1].strip(),
                              "marks": [int(parts[2]), int(parts[3]), int(parts[4])],
                              "exam": int(parts[5])})
            except ValueError:
                pass #A line with letters where numbers should be is skipped
    return found


def saveStudents():
    #The file is rewritten from the list every time, so add, delete and update all end up in studentMarks.txt, in the same format the program reads
    file = open(path, "w", encoding="utf-8")
    file.write(str(len(students)) + "\n") #First line = number of students
    for s in students:
        file.write(str(s["code"]) + "," + s["name"] + "," + str(s["marks"][0]) + "," +
                   str(s["marks"][1]) + "," + str(s["marks"][2]) + "," + str(s["exam"]) + "\n")
    file.close()