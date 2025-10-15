import tkinter as tk
from tkinter import messagebox

def submit_form():
    name = entry_name.get()
    phone = entry_phone.get()
    email = entry_email.get()
    address = entry_address.get("1.0", tk.END).strip()
    city = entry_city.get()
    state = entry_state.get()
    pincode = entry_pincode.get()

    if not (name and phone and address and city and state and pincode):
        messagebox.showwarning("Incomplete Form", "Please fill all required fields.")
        return
    
    messagebox.showinfo(
        "Form Submitted",
        f" Address Saved Successfully!\n\n"
        f"Name: {name}\nPhone: {phone}\nEmail: {email}\n"
        f"Address: {address}\nCity: {city}\nState: {state}\nPincode: {pincode}"
    )

    # Clear form fields
    entry_name.delete(0, tk.END)
    entry_phone.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_address.delete("1.0", tk.END)
    entry_city.delete(0, tk.END)
    entry_state.delete(0, tk.END)
    entry_pincode.delete(0, tk.END)

# Main window
root = tk.Tk()
root.title("Address Entry Form")
root.geometry("400x500")
root.resizable(False, False)

# Heading
tk.Label(root, text="Address Entry Form", font=("Arial", 16, "bold")).pack(pady=10)

# Frame for form fields
frame = tk.Frame(root)
frame.pack(pady=10)

# Form Fields
tk.Label(frame, text="Full Name:", font=("Arial", 12)).grid(row=0, column=0, sticky="w", pady=5)
entry_name = tk.Entry(frame, width=30)
entry_name.grid(row=0, column=1, pady=5)

tk.Label(frame, text="Phone:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", pady=5)
entry_phone = tk.Entry(frame, width=30)
entry_phone.grid(row=1, column=1, pady=5)

tk.Label(frame, text="Email:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", pady=5)
entry_email = tk.Entry(frame, width=30)
entry_email.grid(row=2, column=1, pady=5)

tk.Label(frame, text="Address:", font=("Arial", 12)).grid(row=3, column=0, sticky="nw", pady=5)
entry_address = tk.Text(frame, width=22, height=4)
entry_address.grid(row=3, column=1, pady=5)

tk.Label(frame, text="City:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", pady=5)
entry_city = tk.Entry(frame, width=30)
entry_city.grid(row=4, column=1, pady=5)

tk.Label(frame, text="State:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", pady=5)
entry_state = tk.Entry(frame, width=30)
entry_state.grid(row=5, column=1, pady=5)

tk.Label(frame, text="Pincode:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", pady=5)
entry_pincode = tk.Entry(frame, width=30)
entry_pincode.grid(row=6, column=1, pady=5)

# Submit Button
submit_btn = tk.Button(root, text="Submit", font=("Arial", 12, "bold"), bg="blue", fg="white", command=submit_form)
submit_btn.pack(pady=20)

root.mainloop()
