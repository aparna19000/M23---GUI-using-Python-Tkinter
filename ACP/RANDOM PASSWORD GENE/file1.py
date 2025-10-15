import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(entry_length.get())
        if length < 4:
            messagebox.showwarning("Too Short", "Password length should be at least 4 characters.")
            return
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number for password length.")
        return

    # Character sets
    letters = string.ascii_letters      # a-z, A-Z
    digits = string.digits              # 0-9
    symbols = string.punctuation        # special characters

    # Combine all
    all_chars = letters + digits + symbols

    # Random password
    password = ''.join(random.choice(all_chars) for _ in range(length))
    entry_password.delete(0, tk.END)
    entry_password.insert(0, password)

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(entry_password.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# Main window
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x250")
root.resizable(False, False)

# Title
tk.Label(root, text=" Random Password Generator", font=("Arial", 14, "bold")).pack(pady=10)

# Frame for inputs
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Enter Password Length:", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=5)
entry_length = tk.Entry(frame, width=10, font=("Arial", 12))
entry_length.grid(row=0, column=1, pady=5)

# Generate Button
generate_btn = tk.Button(root, text="Generate Password", font=("Arial", 12, "bold"), bg="green", fg="white", command=generate_password)
generate_btn.pack(pady=10)

# Password Output
entry_password = tk.Entry(root, width=35, font=("Arial", 12))
entry_password.pack(pady=5)

# Copy Button
copy_btn = tk.Button(root, text="Copy to Clipboard", font=("Arial", 12), bg="blue", fg="white", command=copy_password)
copy_btn.pack(pady=10)

# Run main loop
root.mainloop()
