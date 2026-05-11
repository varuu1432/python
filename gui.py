import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("Simple GUI Example")
root.geometry("400x300")

# Function
def greet():
    name = name_entry.get()

    if name:
        messagebox.showinfo("Greeting", f"Hello, {name}!")
    else:
        messagebox.showwarning("Warning", "Please enter your name.")

# Label
label = tk.Label(root, text="Enter your name:", font=("Arial", 14))
label.pack(pady=10)

# Entry widget
name_entry = tk.Entry(root, font=("Arial", 14))
name_entry.pack(pady=5)

# Button
greet_button = tk.Button(root, text="Greet Me", font=("Arial", 14), command=greet)
greet_button.pack(pady=20)

# Checkbox
check_var = tk.IntVar()

checkbox = tk.Checkbutton(
    root,
    text="Subscribe to Newsletter",
    variable=check_var
)

checkbox.pack(pady=5)

# Radio buttons
radio_var = tk.StringVar()
radio_var.set("Option1")

radio1 = tk.Radiobutton(root, text="Option 1", variable=radio_var, value="Option1")
radio2 = tk.Radiobutton(root, text="Option 2", variable=radio_var, value="Option2")

radio1.pack()
radio2.pack()

# Start GUI
root.mainloop()
