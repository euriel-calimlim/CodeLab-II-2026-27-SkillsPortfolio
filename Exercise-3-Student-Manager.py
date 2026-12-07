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
    
def getTotal(s):
    #Coursework (3 marks out of 20) plus the exam (out of 100) = a mark out of 160
    return sum(s["marks"]) + s["exam"]


def getResults(s):
    #Returns three values: the coursework total, the overall percentage and the grade
    coursework = sum(s["marks"])
    percent = getTotal(s) / 160 * 100 #The percentage is out of 160, as the brief says
    if percent >= 70:
        grade = "A"
    elif percent >= 60:
        grade = "B"
    elif percent >= 50:
        grade = "C"
    elif percent >= 40:
        grade = "D"
    else:
        grade = "F"
    return coursework, percent, grade

def findStudent(text):
    #Looks for a student by exact student number or by any part of their name, so typing "jake" finds "Jake Hobbs". It returns the student, or None if nobody matches
    text = text.strip().lower() #lower() makes the search ignore capital letters
    if text == "":
        return None
    for s in students:
        if text == str(s["code"]) or text in s["name"].lower():
            return s
    return None


def status(message, good):
    #Shows a message under the table: green when it worked, red when something went wrong
    if good:
        l_status.configure(text=message, fg="#2a7f62")
    else:
        l_status.configure(text=message, fg="#b3261e")

def showStudents(chosen, title, summary=False):
    #Every menu option ends up here, so the table always has the same format.
    #chosen = the list of students to show, summary = whether to show the average
    l_title.configure(text=title)
    l_status.configure(text="")
    table.delete(*table.get_children()) #Clear the old rows before adding the new ones
    total = 0
    for i, s in enumerate(chosen): #Enumerate gives the row number i as well as the student
        coursework, percent, grade = getResults(s)
        row = (s["name"], s["code"], str(coursework) + " / 60", str(s["exam"]) + " / 100",
               str(round(percent, 1)) + "%", grade)
        if i % 2 == 0: #Even rows and odd rows get different colours (see tag_configure)
            tag = "even"
        else:
            tag = "odd"
        table.insert("", END, values=row, tags=(tag,))
        total += percent
    if summary and len(chosen) > 0:
        #The average is the total of all the percentages divided by the number of students
        l_summary.configure(text="Number of students: " + str(len(chosen)) +
                            "          Average percentage: " + str(round(total / len(chosen), 1)) + "%")
    else:
        l_summary.configure(text="")


def pickRow(event):
    #Runs when a row is clicked: copies that student's number into the search box, so options 2, 7 and 8 work without typing. [1] is the second column, the student number
    picked = table.selection()
    if len(picked) > 0:
        e_search.delete(0, END)
        e_search.insert(0, str(table.item(picked[0])["values"][1]))

#Menu options 
def viewAll():
    showStudents(students, "All student records", True)
    if len(students) == 0:
        status("No students loaded. Check that studentMarks.txt is in the same folder as this file.", False)


def showOne(event=None):
    #event=None means this works for the menu button and for pressing Enter in the search box
    s = findStudent(e_search.get())
    if s is None:
        status("No student found. Type a name or a student number first.", False)
        return
    showStudents([s], "Individual student record")  #The table needs a list, so the one student goes in []


def showExtreme(highest):
    #One function for both option 3 and 4: highest=True finds the top mark, False the lowest
    if len(students) == 0:
        status("There are no students loaded.", False)
        return
    totals = []
    for s in students:
        totals.append(getTotal(s))
    if highest:
        best = max(totals)
        title = "Student with the highest total score"
    else:
        best = min(totals)
        title = "Student with the lowest total score"
    chosen = [] #A list instead of one student, because two could tie
    for s in students:
        if getTotal(s) == best:
            chosen.append(s)
    showStudents(chosen, title)


def sortStudents(descending):
    #sorted() makes a new ordered copy: key=getTotal sorts by overall mark and reverse=True gives highest first. The order in the file does not change
    ordered = sorted(students, key=getTotal, reverse=descending)
    if descending:
        title = "Sorted by overall mark (highest first)"
    else:
        title = "Sorted by overall mark (lowest first)"
    showStudents(ordered, title, True)

def addStudent():
    openForm("Add a student", None) #None means there is no existing student to fill in


def updateStudent():
    s = findStudent(e_search.get())
    if s is None:
        status("No student found. Type a name or a student number first.", False)
        return
    openForm("Update student", s) #The popup is filled in with this student's details


def deleteStudent():
    s = findStudent(e_search.get())
    if s is None:
        status("No student found. Type a name or a student number first.", False)
        return
    #askyesno returns True only if the user clicks Yes, which protects against accidents
    if messagebox.askyesno("Delete student", "Delete " + s["name"] + " (" + str(s["code"]) + ")?"):
        students.remove(s)
        saveStudents() #Update the file so the delete is permanent
        showStudents(students, "All student records", True)
        status(s["name"] + " was deleted and the file was updated.", True)
   
    #The Add/Update popup 
def openForm(title, student):
    #One popup window does both jobs: student is None when adding a new student,or the student's dictionary when updating, so the same code is reused
    win = Toplevel(root) #Toplevel is a second window on top of the main one
    win.title(title)
    win.config(bg="#fdfbf5", padx=25, pady=20)
    win.resizable(False, False)
    form["win"] = win
    form["student"] = student
    form["entries"] = []

    labels = ["Name", "Student number (1000-9999)", "Coursework 1 (out of 20)",
              "Coursework 2 (out of 20)", "Coursework 3 (out of 20)", "Exam mark (out of 100)"]
    values = ["", "", "", "", "", ""]
    if student is not None: #When updating, the boxes start with the old details
        values = [student["name"], student["code"], student["marks"][0],
                  student["marks"][1], student["marks"][2], student["exam"]]

    Label(win, text=title, bg="#fdfbf5", fg="#e76f51", font=(TITLE_FONT, 16, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 12))
    for i in range(6): #A loop builds the six label + entry pairs
        Label(win, text=labels[i], bg="#fdfbf5", fg="#264653", font=(BODY_FONT, 12)).grid(row=i + 1, column=0, sticky=W, pady=4)
        entry = Entry(win, font=(BODY_FONT, 12), width=18, relief="solid", bd=1)
        entry.insert(0, str(values[i]))
        entry.grid(row=i + 1, column=1, padx=(10, 0), pady=4)
        form["entries"].append(entry) #saved in the list so saveForm() can read them later
    form["entries"][0].focus()

    form["error"] = Label(win, text="", bg="#fdfbf5", fg="#b3261e", font=(BODY_FONT, 11, "bold"))
    form["error"].grid(row=7, column=0, columnspan=2, pady=6)
    Button(win, text="Save", command=saveForm, bg="#e76f51", fg="white", activebackground="#d4583a",
           activeforeground="white", relief="flat", cursor="hand2", font=(BODY_FONT, 13, "bold"),
           pady=4).grid(row=8, column=0, columnspan=2, sticky="we")

def saveForm():
    values = []
    for entry in form["entries"]:
        values.append(entry.get().strip()) #Collect the text from all six boxes
    name = values[0]

    #Every check happens before anything is saved, and each one stops the function with return and shows a message in the popup, so bad data never reaches the file
    try:
        code = int(values[1])
        marks = [int(values[2]), int(values[3]), int(values[4]), int(values[5])]
    except ValueError: #int() fails if the user typed letters or left a box empty
        form["error"].configure(text="The number and marks must be whole numbers")
        return
    if name == "" or "," in name: #A comma in a name would break the comma-separated file
        form["error"].configure(text="Enter a name (commas are not allowed)")
        return
    if code < 1000 or code > 9999:
        form["error"].configure(text="Student number must be 1000 to 9999")
        return
    limits = [20, 20, 20, 100] #Maximum for each of the three coursework marks, then the exam
    for i in range(4):
        if marks[i] < 0 or marks[i] > limits[i]:
            form["error"].configure(text="Marks must be between 0 and " + str(limits[i]))
            return
    for s in students:
    # "is not" lets a student keep their own number when being updated, but blocks a number that belongs to someone else
        if s["code"] == code and s is not form["student"]:
            form["error"].configure(text="That student number is already taken.")
            return

    if form["student"] is None:
        #Adding: marks[:3] is the first three values (coursework), marks[3] is the exam
        students.append({"code": code, "name": name, "marks": marks[:3], "exam": marks[3]})
        message = name + " was added and the file was updated."
    else:
        #Updating: change the existing dictionary in place
        s = form["student"]
        s["code"] = code
        s["name"] = name
        s["marks"] = marks[:3]
        s["exam"] = marks[3]
        message = name + " was updated and the file was updated."
    saveStudents() #Write the change to studentMarks.txt
    form["win"].destroy() #Closes the popup
    showStudents(students, "All student records", True)
    status(message, True)


#Loads the students once when the program starts, into a list that all the functions use
students = loadStudents()

#Main window
root = Tk()
root.title("Student Manager")
root.geometry("1150x640")
root.minsize(1000, 560)
root.config(bg="#264653")
#weight=1 tells the right-hand column and the row to take any extra space, so the table gets bigger when the window is maximised while the menu stays the same width
root.columnconfigure(1, weight=1)
root.rowconfigure(0, weight=1)

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", background="#fdfbf5", fieldbackground="#fdfbf5", foreground="#264653",
                rowheight=32, font=(BODY_FONT, 12), borderwidth=0)
style.configure("Treeview.Heading", background="#264653", foreground="#f4f1de", font=(BODY_FONT, 12, "bold"),
                relief="flat", padding=8)
style.map("Treeview.Heading", background=[("active", "#1b3340")])
style.map("Treeview", background=[("selected", "#e76f51")], foreground=[("selected", "white")])

# left side: the menu
sidebar = Frame(root, bg="#264653", padx=20, pady=20)
sidebar.grid(row=0, column=0, sticky="ns")
Label(sidebar, text="Student\nManager", bg="#264653", fg="#f4f1de", font=(TITLE_FONT, 26, "bold"),
      justify=LEFT).pack(anchor=W, pady=(0, 15))

#Each menu item is a pair of (button text, function to run). lambda is used where the function needs an argument, because command= can only call a function with no brackets
menuItems = [("View all student records", viewAll),
             ("View individual record", showOne),
             ("Highest total score", lambda: showExtreme(True)),
             ("Lowest total score", lambda: showExtreme(False)),
             ("Sort: Highest first", lambda: sortStudents(True)),
             ("Sort: Lowest first", lambda: sortStudents(False)),
             ("Add a student record", addStudent),
             ("Delete a student record", deleteStudent),
             ("Update a student record", updateStudent)]
for text, command in menuItems: #One loop makes all the menu buttons instead of nine copies
    Button(sidebar, text=text, command=command, width=26, anchor=W, bg="#f4f1de", fg="#264653",
           activebackground="#e3dfc8", relief="flat", cursor="hand2", font=(BODY_FONT, 12, "bold"),
           padx=10, pady=5).pack(pady=3)
Button(sidebar, text="Quit", command=root.destroy, width=26, bg="#1b3340", fg="#f4f1de",
       activebackground="#12252f", activeforeground="#f4f1de", relief="flat", cursor="hand2",
       font=(BODY_FONT, 12, "bold"), pady=5).pack(pady=(25, 0))

#On the right side: search bar, title, table, summary and a status line
right = Frame(root, bg="#fdfbf5", padx=20, pady=15)
right.grid(row=0, column=1, sticky="nsew", padx=(0, 20), pady=20)
right.columnconfigure(0, weight=1)
right.rowconfigure(2, weight=1) #Row 2 is the table, so it takes the spare height

bar = Frame(right, bg="#fdfbf5")
bar.grid(row=0, column=0, columnspan=2, sticky="we")
Label(bar, text="Student name or number (click a row, or type)", bg="#fdfbf5",
      fg="#264653", font=(BODY_FONT, 12)).pack(side=LEFT)
e_search = Entry(bar, font=(BODY_FONT, 13), width=16, relief="solid", bd=1)
e_search.pack(side=LEFT, padx=10)
e_search.bind("<Return>", showOne) #Pressing Enter in the box does the same as option 2

l_title = Label(right, text="", bg="#fdfbf5", fg="#e76f51", font=(TITLE_FONT, 16, "bold"))
l_title.grid(row=1, column=0, sticky=W, pady=(12, 6))

#The table: show="headings" hides the empty first column, and the six columns are setup in a loop with a heading, a width and an alignment (names left, everything else centred)
columns = ("name", "number", "coursework", "exam", "overall", "grade")
table = ttk.Treeview(right, columns=columns, show="headings", selectmode="browse")
headings = ["Student Name", "Student Number", "Coursework", "Exam", "Overall %", "Grade"]
widths = [230, 120, 110, 100, 100, 70]
for i in range(6):
    table.heading(columns[i], text=headings[i])
    if i == 0:
        table.column(columns[i], width=widths[i], anchor=W)
    else:
        table.column(columns[i], width=widths[i], anchor=CENTER)
table.tag_configure("even", background="#fdfbf5") #These two tags give the striped rows
table.tag_configure("odd", background="#f1ece0")
table.bind("<<TreeviewSelect>>", pickRow)  #Runs pickRow whenever a row is clicked
table.grid(row=2, column=0, sticky="nsew")
scroll = Scrollbar(right, command=table.yview)
scroll.grid(row=2, column=1, sticky="ns")
table.configure(yscrollcommand=scroll.set)  #Links the scrollbar and the table both ways

l_summary = Label(right, text="", bg="#fdfbf5", fg="#264653", font=(BODY_FONT, 13, "bold"))
l_summary.grid(row=3, column=0, sticky=W, pady=(10, 0))
l_status = Label(right, text="", bg="#fdfbf5", font=(BODY_FONT, 12, "bold"))
l_status.grid(row=4, column=0, sticky=W, pady=(4, 0))

viewAll() #Show every student as soon as the program opens
root.mainloop()