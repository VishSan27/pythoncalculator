import tkinter as tk

# Function to update the input field
def button_click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + value)

# Function to evaluate the expression
def evaluate_expression():
    try:
        result = eval(entry.get())  # Evaluate the expression entered in the entry widget
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except Exception as e:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# Function to clear the input field
def clear():
    entry.delete(0, tk.END)

# Create the main window
root = tk.Tk()
root.title("Basic Calculator")

# Create the input field
entry = tk.Entry(root, width=14, font=("Arial", 24), borderwidth=2, relief="solid", justify="right")
entry.grid(row=0, column=0, columnspan=4)

# Buttons for digits and operators
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
    ('C', 5, 0)
]

# Create and place the buttons
for (text, row, col) in buttons:
    if text == "=":
        button = tk.Button(root, text=text, font=("Arial", 18), width=4, height=2, command=evaluate_expression)
    elif text == "C":
        button = tk.Button(root, text=text, font=("Arial", 18), width=4, height=2, command=clear)
    else:
        button = tk.Button(root, text=text, font=("Arial", 18), width=4, height=2, command=lambda value=text: button_click(value))
    button.grid(row=row, column=col)

# Start the Tkinter event loop
root.mainloop()
