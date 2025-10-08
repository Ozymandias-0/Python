import tkinter #Holds the calculator GUI

button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "=" ]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values) # 5
column_count = len(button_values[0]) # 4

color_one = "#662222"
color_two = "#842A3B"
color_three = "#A3485A"
color_four = "#F5DAA7"
color_five = "#491717"

# Window setup
window = tkinter.Tk() # creates the window
window.title("Calculator") # sets the title of the window
window.resizable(False, False) # makes the window non-resizable

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("Arial", 45), background=color_one, 
                      foreground=color_four, anchor="e", width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                 width=column_count-1, height=1,
                                 command=lambda value=value: button_clicked(value))
        
        if value in top_symbols:
            button.config(foreground=color_five, background=color_three)
        elif value in right_symbols:
            button.config(foreground=color_two, background=color_four)
        else:
            button.config(foreground=color_four, background=color_five)

        button.grid(row=row+1, column=column) # +1 to account for the label row
frame.pack()

# Operand Operator Operand
A = "0"
Operator = None
B = None

def remove_zero_decimal(num):
    if num % 1 == 0: # if the number is whole
        num = int(num) # convert to int to remove decimal point
    return str(num)

def button_clicked(value):
    global right_symbols, top_symbols, label, A, B, Operator

    if value in right_symbols:
        if value == "=":
            if A is not None and Operator is not None:
                B = label["text"] # get the current value from the label
                numA = float(A)
                numB = float(B)

                if Operator == "+":
                    label["text"] = remove_zero_decimal(numA + numB)
                elif Operator == "-":
                    label["text"] = remove_zero_decimal(numA - numB)
                elif Operator == "×":
                    label["text"] = remove_zero_decimal(numA * numB)
                elif Operator == "÷":
                    if numB == 0:
                        label["text"] = "Error"
                    else:
                        label["text"] = remove_zero_decimal(numA / numB)
    

                A = label["text"] # set A to the result for potential further calculations
                B = None
                Operator = None
        elif value in "+-×÷":
            if Operator is None: # only set A and Operator if they haven't been set yet
                A = label["text"] # get the current value from the label
                label["text"] = "0" # reset the label for the next number
                B = "0"
            
            Operator = value

    elif value in top_symbols:
        if value == "AC": # All Clear
            A = "0"
            B = None
            Operator = None
            label["text"] = "0"
        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result) # convert back to string for the label
        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result) # convert back to string for the label

    else: # Numbers and decimal point
        if value == ".":
            if value not in label["text"]: # only add a decimal if there isn't one already
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0": # if the label is 0, replace it so we don't get leading zeros
                label["text"] = value
            elif label["text"] == "Error": 
                label["text"] = value
            else:
                label["text"] += value # append the number to the label
        elif value == "√":
            result = float(label["text"]) ** 0.5
            label["text"] = remove_zero_decimal(result) # convert back to string for the label

# Center the window on the screen
window.update() # updates the window to new dimensions
window_width = window.winfo_width() 
# gets the width of the window

window_height = window.winfo_height() 
# gets the height of the window

screen_width = window.winfo_screenwidth() 
# gets the width of the user's screen

screen_height = window.winfo_screenheight() 
# gets the height of the user's screen

window_x = int((screen_width / 2) - (window_width / 2)) 
# calculates the x coordinate
# Since the screen width and height is divided by 2, the window will be centered
window_y = int((screen_height / 2) - (window_height / 2)) 
# calculates the y coordinate
# Setting it to an integer will prevent errors

# Formats the window position "(width)x(height)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")
# f string allows you to inject variables into a string
# By taking the window width and height, there will be an offset from the top left corner

window.mainloop() # runs the window infinitely until closed
