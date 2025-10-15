import tkinter as tk
from tkinter import messagebox

def convert_to_cm():
    try:
        inches = float(entry_inch.get())
        cm = inches * 2.54
        label_result.config(text=f"{cm:.2f} cm")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# Create main window
root = tk.Tk()
root.title("Inch to Centimeter Converter")
root.geometry("300x200")
root.resizable(False, False)

# Title Label
title_label = tk.Label(root, text="Inch to Cm Converter", font=("Arial", 14, "bold"))
title_label.pack(pady=10)

# Input field
frame = tk.Frame(root)
frame.pack(pady=5)

tk.Label(frame, text="Inches: ", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)
entry_inch = tk.Entry(frame, font=("Arial", 12), width=10)
entry_inch.pack(side=tk.LEFT)

# Convert button
convert_button = tk.Button(root, text="Convert", font=("Arial", 12), command=convert_to_cm)
convert_button.pack(pady=10)

# Result label
label_result = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="blue")
label_result.pack(pady=5)

# Run the main loop
root.mainloop()
