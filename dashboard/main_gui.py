import tkinter as tk
from tkinter import ttk
import subprocess

def run_script(path):
    subprocess.Popen(["python", path])

root = tk.Tk()
root.title("Smart Home AI Dashboard")
root.geometry("450x450")
root.configure(bg="#1e1e2e")

style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", padding=10, font=("Segoe UI", 12), width=30)

tk.Label(root, text="Smart Home AI Dashboard", bg="#1e1e2e", fg="white",
         font=("Segoe UI", 18, "bold")).pack(pady=20)

ttk.Button(root, text="🎤 Voice Command Control",
           command=lambda: run_script("../voice_control/voice_control.py")).pack(pady=10)

ttk.Button(root, text="😐 Emotion Detection",
           command=lambda: run_script("../emotion_detection/detect_emotion.py")).pack(pady=10)

ttk.Button(root, text="💨 Gas Detection",
           command=lambda: run_script("../gas_detection/gas_sensor.py")).pack(pady=10)

ttk.Button(root, text="🪟 Window & Power Control",
           command=lambda: run_script("../power_control/control_gui.py")).pack(pady=10)

ttk.Button(root, text="🚨 Emergency Email Alert",
           command=lambda: run_script("../alerts/email_alert.py")).pack(pady=10)

tk.Button(root, text="❌ Exit", command=root.destroy,
          bg="#ff5555", fg="white", font=("Segoe UI", 12)).pack(pady=20)

root.mainloop()
