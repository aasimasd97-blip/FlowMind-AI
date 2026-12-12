
import customtkinter as ctk
import subprocess
import sys
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent

# Application appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("FlowMind AI | Intelligent Automation")
app.geometry("1100x720")
app.minsize(900, 650)

app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)

# Activity logging
def log(message):
    timestamp = datetime.now().strftime("%H:%M:%S")
    console.insert("end", f"[{timestamp}] {message}\n")
    console.see("end")

# Execute existing modules
def run_script(filename):
    path = BASE_DIR / filename

    if not path.exists():
        log(f"Error: {filename} not found.")
        return

    try:
        subprocess.Popen(
            [sys.executable, str(path)],
            cwd=str(BASE_DIR),
            creationflags=subprocess.CREATE_NEW_CONSOLE
        )
        log(f"Launched: {filename}")
    except Exception as error:
        log(f"Error: {error}")

# Sidebar
sidebar = ctk.CTkFrame(
    app, width=230, corner_radius=0,
    fg_color="#111827"
)
sidebar.grid(row=0, column=0, sticky="nsew")
sidebar.grid_propagate(False)

ctk.CTkLabel(
    sidebar, text="FlowMind AI",
    font=("Segoe UI", 26, "bold"),
    text_color="#818CF8"
).pack(pady=(30, 5))

ctk.CTkLabel(
    sidebar, text="Intelligent Automation",
    text_color="#94A3B8"
).pack(pady=(0, 30))

modules = [
    ("Capture Screen", "screen_capture.py"),
    ("Record Activity", "activity_recorder.py"),
    ("Screen Recognition", "screen_recognition.py"),
    ("Train ML Model", "workflow_learning.py"),
    ("Execute Workflow", "workflow_automation.py"),
    ("Error Recovery", "error_recovery.py")
]

for name, filename in modules:
    ctk.CTkButton(
        sidebar,
        text=name,
        height=42,
        corner_radius=8,
        fg_color="transparent",
        hover_color="#312E81",
        anchor="w",
        command=lambda f=filename: run_script(f)
    ).pack(fill="x", padx=15, pady=5)

# Theme selector
ctk.CTkOptionMenu(
    sidebar,
    values=["Dark", "Light", "System"],
    command=ctk.set_appearance_mode
).pack(side="bottom", padx=20, pady=25)

# Main dashboard
main = ctk.CTkScrollableFrame(
    app, corner_radius=0
)
main.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)

ctk.CTkLabel(
    main,
    text="Workspace Overview",
    font=("Segoe UI", 30, "bold")
).pack(anchor="w", padx=15, pady=(15, 5))

ctk.CTkLabel(
    main,
    text="Learn. Automate. Adapt.",
    font=("Segoe UI", 15),
    text_color="#94A3B8"
).pack(anchor="w", padx=15)

# Statistics cards
stats = ctk.CTkFrame(main, fg_color="transparent")
stats.pack(fill="x", pady=25)

cards = [
    ("Modules", "06"),
    ("ML Engine", "K-Means"),
    ("Vision", "EasyOCR"),
    ("Processing", "CPU")
]

for i, (name, value) in enumerate(cards):
    stats.grid_columnconfigure(i, weight=1)

    card = ctk.CTkFrame(
        stats, corner_radius=15, height=110
    )
    card.grid(row=0, column=i, padx=6, sticky="nsew")

    ctk.CTkLabel(
        card, text=name,
        text_color="#94A3B8"
    ).pack(pady=(15, 5))

    ctk.CTkLabel(
        card, text=value,
        font=("Segoe UI", 23, "bold"),
        text_color="#818CF8"
    ).pack(pady=(0, 15))

# Quick actions
ctk.CTkLabel(
    main, text="Quick Actions",
    font=("Segoe UI", 20, "bold")
).pack(anchor="w", padx=15)

actions = ctk.CTkFrame(main, fg_color="transparent")
actions.pack(fill="x", pady=15)

actions.grid_columnconfigure((0, 1), weight=1)

for i, (name, filename) in enumerate(modules):
    ctk.CTkButton(
        actions,
        text=name,
        height=50,
        corner_radius=10,
        fg_color="#4F46E5",
        hover_color="#3730A3",
        font=("Segoe UI", 14),
        command=lambda f=filename: run_script(f)
    ).grid(
        row=i // 2, column=i % 2,
        padx=7, pady=7, sticky="ew"
    )

# Activity console
ctk.CTkLabel(
    main, text="Activity Console",
    font=("Segoe UI", 20, "bold")
).pack(anchor="w", padx=15, pady=10)

console = ctk.CTkTextbox(
    main,
    height=150,
    corner_radius=12,
    font=("Consolas", 12)
)
console.pack(fill="x", padx=10, pady=5)

log("FlowMind AI initialized.")
log("Waiting for user action.")

app.mainloop()
