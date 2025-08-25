import tkinter as tk

# Create a Tkinter window
root = tk.Tk()
root.geometry("340x480")
root.title("Calculator")

# Create a variable to store the display text
display = tk.StringVar()
display.set("0")

# Function to update the calculator display
def update_display(value):
    current_text = display.get()

    if current_text in ["Error", "ZeroDivisionError"]:
        # If error shown, replace it with the button value
        if value in "+*/%":
            return  # Still prevent operators first
        else:
            display.set(value)
            return

    if current_text == "0":
        if value in "+*/%":
            return  # Prevent operators first
        else:
            display.set(value)
    else:
        if current_text[-1] in "+-*/%" and value in "+-*/%":
            display.set(current_text[:-1] + value)
        else:
            display.set(current_text + value)

# Function to perform calculation
def calculate():
    try:
        result = eval(display.get())
        display.set(str(result))
    except ZeroDivisionError:
        display.set("Error")
    except:
        display.set("Error")

# Clear function
def clear():
    display.set("0")

# Backspace function
def backspace():
    current_text = display.get()
    if current_text in ["Error", "Error"]:
        display.set("0")
    else:
        new_text = current_text[:-1]
        display.set(new_text if new_text else "0")

# Display
display_entry = tk.Entry(root, textvariable=display, font=("Arial", 30), bd=10, insertwidth=2, width=16, borderwidth=4, justify="right")
display_entry.grid(row=0, column=0, columnspan=4, pady=20)

# Button layout
buttons = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("0", ".", "=", "+"),
]

for row_index, row in enumerate(buttons, start=1):
    for col_index, button in enumerate(row):
        if button == "=":
            action = calculate
        else:
            action = lambda b=button: update_display(b)
        tk.Button(root, text=button, padx=20, pady=20, font=("Arial", 18), command=action).grid(row=row_index, column=col_index, sticky="nsew", padx=5, pady=5)

# Add C button
tk.Button(root, text="C", padx=20, pady=20, font=("Arial", 18), command=clear).grid(row=5, column=0, sticky="nsew", padx=5, pady=5)

# Add % button in middle
tk.Button(root, text="%", padx=20, pady=20, font=("Arial", 18), command=lambda: update_display("%")).grid(row=5, column=1, sticky="nsew", padx=5, pady=5)

# Empty label for spacing
tk.Label(root).grid(row=5, column=2, sticky="nsew")

# Add backspace button
tk.Button(root, text="←", padx=20, pady=20, font=("Arial", 18), command=backspace).grid(row=5, column=3, sticky="nsew", padx=5, pady=5)

# Make all columns and rows expand equally
for i in range(4):
    root.grid_columnconfigure(i, weight=1)
for i in range(6):
    root.grid_rowconfigure(i, weight=1)

# Run the app
root.mainloop()