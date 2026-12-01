import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

def find_letter(batchsizeindex, insplevelindex):
    # Define the table as a list of lists
    table = [
        ['A', 'A', 'A', 'A', 'A', 'A', 'B'],
        ['A', 'A', 'A', 'A', 'A', 'B', 'C'],
        ['A', 'A', 'B', 'B', 'B', 'C', 'D'],
        ['A', 'B', 'B', 'C', 'C', 'D', 'E'],
        ['B', 'B', 'C', 'C', 'C', 'E', 'F'],
        ['B', 'B', 'C', 'D', 'D', 'F', 'G'],
        ['B', 'C', 'D', 'E', 'E', 'G', 'H'],
        ['B', 'C', 'D', 'E', 'F', 'H', 'J'],
        ['C', 'C', 'E', 'F', 'G', 'J', 'K'],
        ['C', 'D', 'E', 'G', 'H', 'K', 'L'],
        ['C', 'D', 'F', 'G', 'J', 'L', 'M'],
        ['C', 'D', 'F', 'H', 'K', 'M', 'N'],
        ['D', 'E', 'G', 'J', 'L', 'N', 'P'],
        ['D', 'E', 'G', 'J', 'M', 'P', 'Q'],
        ['D', 'E', 'H', 'K', 'N', 'Q', 'R']
    ]
    # Extract the letter at the specified index
    row = table[batchsizeindex]
    return row[insplevelindex]

def normalsingle(aqllist, letter):
    table = [
        [2, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 30, 31],
        [3, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 30, 31, 44, 45],
        [5, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 30, 31, 44, 45, 44, 45],
        [8, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45],
        [13, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45],
        [20, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45],
        [32, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 21, 22, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45],
        [50, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 21, 22, 21, 22, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45],
        [80, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45],
        [125, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45],
        [200, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45],
        [315, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45],
        [500, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45],
        [800, 0, 1, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45],
        [1250, 0, 1, 0, 1, 1, 2, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45],
        [2000, 0, 1, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 21, 22, 30, 31, 44, 45, 44, 45, 44, 45, 44, 45]
    ]

    lettervalues = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'J', 'K', 'L', 'M', 'N', 'Q', 'P', 'R']
    letterindex = lettervalues.index(letter)
    row = table[letterindex]
    samplesize = row[0]
    print(samplesize)
    options = [" ", "0.01", "0.015", "0.025", "0.04", "0.065", "0.1", "0.15", "0.25", "0.4", "0.65", "1", "1.5", "2.5", "4", "6.5", "10", "15", "25", "40", "65", "100", "150", "250", "400", "650", "1000"]

    aqllistvalues = []

    for item in aqllist:
        aqlindex = options.index(item)
        if aqlindex == 0:
            ac = (' ')
            re = (' ')
        elif aqlindex == 1:
            ac = table[letterindex][aqlindex]
            print(ac)
            re = table[letterindex][aqlindex + 1]
            print(re)
        else:
            ac = table[letterindex][2 * aqlindex - 1]
            print(ac)
            re = table[letterindex][2 * aqlindex]
            print(re)
        aqllistvalues.append([ac, re])
    return samplesize, aqllistvalues


def get_user_inputs():
    # Get the text from the entry widget
    batchsize = user_entry.get()
    insplevel = poziom.get()

    # Error exception
    if batchsize.isdigit() and int(batchsize) > 1:
        print(f"Value entered for batch size: {int(batchsize)}")
    else:
        messagebox.showerror("Error", "Invalid value. Please enter an integer greater than 1.")
        return

    aqlf1 = aql1.get()
    aqlf2 = aql2.get()
    aqlf3 = aql3.get()
    aqlf4 = aql4.get()
    aqlf5 = aql5.get()
    severity2 = severity.get()
    degrees2 = degrees.get()
    aqllist = [aqlf1, aqlf2, aqlf3, aqlf4, aqlf5]

    # Define batchsize and insplevel values
    insplevels = [
        "Special (S-1)", "Special (S-2)", "Special (S-3)", "Special (S-4)",
        "General (I)", "General (II)", "General (III)"
    ]
    batchsizes = [
        (2, 8), (9, 15), (16, 25), (26, 50), (51, 90), (91, 150), (151, 280),
        (281, 500), (501, 1200), (1202, 3200), (3201, 10000), (10001, 35000),
        (35001, 150000), (150001, 500000)
    ]
    new_range = (500001, float('inf'))
    batchsizes.append(new_range)

    batchsizeindex = None

    for index, (start, end) in enumerate(batchsizes):
        if start <= int(batchsize) <= end:
            batchsizeindex = index

    insplevelindex = insplevels.index(insplevel)
    letter = find_letter(batchsizeindex, insplevelindex)

    samplesize = None
    aqllistvalues = []

    if severity2 == "Normal inspection" and degrees2 == "Single sampling plan":
        samplesize, aqllistvalues = normalsingle(aqllist, letter)

    text_widget['state'] = 'normal'
    # Append some text to the current text
    new_text = (
        f"Batch size: {batchsize}  |  Inspection level: {insplevel}"
        + f"\nInspection severity: {severity2}  |  Sampling plan: {degrees2}"
        + f"\nSample size: {samplesize}  |  Code letter: {letter}\n"
    )
    for aqlx in aqllist:
        if not (aqlx == " "):
            aqlxindex = aqllist.index(aqlx)
            new_text += f"AQL = {aqlx}  |  Ac = {aqllistvalues[aqlxindex][0]}  Re = {aqllistvalues[aqlxindex][1]}\n"
    new_text += "---------------------------------------------------------------------------------------------------------\n"
    text_widget.insert(tk.END, f"{new_text}")
    text_widget['state'] = 'disabled'


# Create the main window
root = tk.Tk()
root.title("AQL Tool")
root.geometry("583x530")

# Create labels using place layout
label = tk.Label(root, text="Batch size:")
label.place(x=20, y=20)

# Create an entry widget for user input using place layout
user_entry = tk.Entry(root)
user_entry.place(x=115, y=20, width=50)

# Create labels for the dropdown menu options using place layout
label2 = tk.Label(root, text="Inspection level:")
label2.place(x=170, y=20)

poziom = tk.StringVar()
poziom.set("General (II)")  # Default selection

# Use ttk.Combobox instead of OptionMenu for the dropdown menu
dropdown_menu = ttk.Combobox(root, textvariable=poziom, width=11)
dropdown_menu['values'] = (
    "Special (S-1)", "Special (S-2)", "Special (S-3)", "Special (S-4)",
    "General (I)", "General (II)", "General (III)"
)
dropdown_menu.current(5)  # Set the default index to 5
dropdown_menu.place(x=277, y=20)

# AQL factors
options = [" ", 0.01, 0.015, 0.025, 0.04, 0.065, 0.1, 0.15, 0.25, 0.4, 0.65, 1, 1.5, 2.5, 4, 6.5, 10, 15, 25, 40, 65, 100, 150, 250, 400, 650, 1000]

label4 = tk.Label(root, text="Acceptable Quality Limit (AQL)")
label4.place(x=17, y=60)

# Create a frame to hold the comboboxes
frame2 = tk.Frame(root, bg='lightgray', relief=tk.GROOVE, borderwidth=3)
frame2.place(x=10, y=85, width=372, height=72)

# Create the first combobox inside the frame
aql1 = ttk.Combobox(frame2, values=options, width=5)
aql1.set(0.065)
aql1.place(x=10, y=20)

# Create the second combobox inside the frame
aql2 = ttk.Combobox(frame2, values=options, width=5)
aql2.set(2.5)
aql2.place(x=77, y=20)

# Create the third combobox inside the frame
aql3 = ttk.Combobox(frame2, values=options, width=5)
aql3.set(4)
aql3.place(x=144, y=20)

# Create the fourth combobox inside the frame
aql4 = ttk.Combobox(frame2, values=options, width=5)
aql4.set(" ")
aql4.place(x=211, y=20)

# Create the fifth combobox inside the frame
aql5 = ttk.Combobox(frame2, values=options, width=5)
aql5.set(" ")
aql5.place(x=278, y=20)

# Create a section header label using place layout
label5 = tk.Label(root, text="Advanced")
label5.place(x=443, y=20)

frame = tk.Frame(root, bg='lightgray', relief=tk.GROOVE, borderwidth=3)
frame.place(x=400, y=45, width=179, height=148)

label4 = tk.Label(frame, text="Inspection severity")
label4.place(x=9, y=12)

severity = tk.StringVar()
severity.set("Normal inspection")

# Use ttk.Combobox instead of OptionMenu for the dropdown menu
dropdown_menu2 = ttk.Combobox(frame, textvariable=severity, width=17)
dropdown_menu2['values'] = ("Reduced inspection", "Normal inspection", "Tightened inspection")
dropdown_menu2.current(1)  # Set the default index to 1
dropdown_menu2.place(x=9, y=35)

label3 = tk.Label(frame, text="Sampling plan type")
label3.place(x=9, y=77)

degrees = tk.StringVar()
degrees.set("Single sampling plan")  # Default selection

# Use ttk.Combobox instead of OptionMenu for the dropdown menu
dropdown_menu3 = ttk.Combobox(frame, textvariable=degrees, width=17)
dropdown_menu3['values'] = ("Single sampling plan", "Double sampling plan", "Multiple sampling plan")
dropdown_menu3.current(0)  # Set the default index to 0
dropdown_menu3.place(x=9, y=100)

# Create a button to trigger the input validation using place layout
button = tk.Button(root, text="Confirm", command=get_user_inputs)
button.place(x=293, y=160)  # Adjusted x position

# Create a frame for the Text widget and scrollbar
text_frame = tk.Frame(root)
text_frame.place(x=5, y=202)

# Create a Scrollbar widget
scrollbar = tk.Scrollbar(text_frame)

# Create a Text widget with vertical scrollbar
text_widget = tk.Text(text_frame, height=15, width=69, font=('Segoe UI', 11))
text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Configure the Scrollbar to control the Text widget's scroll
scrollbar.config(command=text_widget.yview)
text_widget.config(yscrollcommand=scrollbar.set)

# Add the scrollbar to the frame
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Start the Tkinter event loop
root.mainloop()