import tkinter as tk
from tkinter import messagebox
import re

EMAIL_FILE = "alert_emails.txt"

# Email format validation
def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def register_email():
    email = email_entry.get().strip()
    
    if not is_valid_email(email):
        messagebox.showerror("Invalid Email", "Please enter a valid email address.")
        return
    
    # Check for duplicates
    try:
        with open(EMAIL_FILE, "r") as f:
            existing_emails = [line.strip() for line in f]
    except FileNotFoundError:
        existing_emails = []

    if email in existing_emails:
        messagebox.showinfo("Already Registered", "This email is already registered.")
        return

    # Save the new email
    with open(EMAIL_FILE, "a") as f:
        f.write(email + "\n")

    messagebox.showinfo("Success", f"✅ {email} added to alert list.")
    email_entry.delete(0, tk.END)

# GUI setup
root = tk.Tk()
root.title("Smart Home Alert Registration")
root.geometry("400x200")
root.resizable(False, False)

tk.Label(root, text="Enter your Email to get Emergency Alerts", font=("Helvetica", 12)).pack(pady=15)

email_entry = tk.Entry(root, font=("Helvetica", 12), width=30)
email_entry.pack()

submit_btn = tk.Button(root, text="Register Email", font=("Helvetica", 11), command=register_email)
submit_btn.pack(pady=10)

root.mainloop()
