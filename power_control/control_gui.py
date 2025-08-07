import tkinter as tk
from tkinter import messagebox

def toggle_window():
    status = window_status.get()
    if status:
        messagebox.showinfo("Window", "🪟 Window Closed for Safety")
    else:
        messagebox.showinfo("Window", "🪟 Window Opened")
    window_status.set(not status)

def toggle_power():
    status = power_status.get()
    if status:
        messagebox.showinfo("Power", "⚡ Power Disconnected")
    else:
        messagebox.showinfo("Power", "⚡ Power Reconnected")
    power_status.set(not status)

root = tk.Tk()
root.title("Window & Power Control")
root.geometry("300x250")

window_status = tk.BooleanVar(value=False)
power_status = tk.BooleanVar(value=False)

tk.Label(root, text="Smart Home Control", font=("Arial", 16, "bold")).pack(pady=20)
tk.Button(root, text="Toggle Window", command=toggle_window).pack(pady=10)
tk.Button(root, text="Toggle Power", command=toggle_power).pack(pady=10)

root.mainloop()
