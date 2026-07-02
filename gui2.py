import customtkinter as ctk
import threading
import time
import requests

import internet
from ai import offlineAI as offlineAI
from ai import online as onlineAI
from informations import wiki
from maths import *

# ---------------- THEME ---------------- #

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("AI Assistant Pro")
app.geometry("1000x650")

# ---------------- INTERNET CHECK ---------------- #

def check_internet():
    try:
        requests.get("https://google.com", timeout=3)
        return True
    except:
        return False

def update_status():
    while True:
        if check_internet():
            app.after(0, lambda: status_label.configure(text="● Online", text_color="green"))
        else:
            app.after(0, lambda: status_label.configure(text="● Offline", text_color="red"))
        time.sleep(3)

# ---------------- TYPE ANIMATION ---------------- #

def type_text(text, index=0):
    """Schedule character-by-character typing on the main thread via app.after()."""
    if index < len(text):
        chatbox.configure(state="normal")
        chatbox.insert("end", text[index])
        chatbox.see("end")
        chatbox.configure(state="disabled")
        app.after(10, type_text, text, index + 1)
    else:
        # Typing done — add trailing newlines
        chatbox.configure(state="normal")
        chatbox.insert("end", "\n\n")
        chatbox.see("end")
        chatbox.configure(state="disabled")

# ---------------- MESSAGE HANDLER ---------------- #

def add_user(msg):
    """Add a user message to the chatbox (must be called from main thread)."""
    chatbox.configure(state="normal")
    chatbox.insert("end", f"\n\U0001f9d1 You: {msg}\n", "user")
    chatbox.see("end")
    chatbox.configure(state="disabled")

def add_ai(msg):
    """Add an AI message with typing animation (must be called from main thread)."""
    chatbox.configure(state="normal")
    chatbox.insert("end", "\n\U0001f916 AI: ", "ai")
    chatbox.see("end")
    chatbox.configure(state="disabled")
    type_text(str(msg))

# ---------------- PROCESS INPUT ---------------- #

def process():
    """Run in a background thread. All UI updates are scheduled on the main thread."""

    user = entry.get()
    app.after(0, lambda: entry.delete(0, "end"))

    if user.strip() == "":
        return

    app.after(0, add_user, user)

    usr = user.lower().strip()

    try:
        idx = usr.index(" ")
        suffix = usr[:idx]
        prefixes = usr[idx+1:]
    except ValueError:
        suffix = usr
        prefixes = ""

    try:

        if usr == "exit":
            app.after(0, app.destroy)

        elif suffix == "wiki":
            result = wiki(prefixes)
            app.after(0, add_ai, result if result else "No result found.")

        elif suffix == "search":
            internet.search(prefixes)
            app.after(0, add_ai, "Search opened in your browser.")

        elif suffix == "open":
            internet.open_website(prefixes)
            app.after(0, add_ai, f"Opening {prefixes}")

        elif suffix == "calc":
            result = calcm(prefixes)
            app.after(0, add_ai, str(result))

        elif suffix == "eq":
            result = eq(prefixes)
            app.after(0, add_ai, str(result))

        elif suffix == "online":
            result = onlineAI(prefixes)
            app.after(0, add_ai, result if result else "No response.")

        elif suffix == "offline":
            result = offlineAI(prefixes)
            app.after(0, add_ai, result if result else "No response.")

        else:
            app.after(0, add_ai, """Commands:
wiki <topic>
search <query>
open <site>   (youtube / facebook / chatgpt / google)
calc <math>
eq <equation>
online <question>
offline <question>""")

    except Exception as e:
        app.after(0, add_ai, f"Error: {e}")

def run():
    threading.Thread(target=process).start()

# ---------------- SIDEBAR ---------------- #

sidebar = ctk.CTkFrame(app, width=180, corner_radius=0)
sidebar.pack(side="left", fill="y")

title = ctk.CTkLabel(sidebar, text="AI MENU", font=("Arial", 18, "bold"))
title.pack(pady=20)

def clear_chat():
    chatbox.configure(state="normal")
    chatbox.delete("1.0", "end")
    chatbox.configure(state="disabled")

btn1 = ctk.CTkButton(sidebar, text="New Chat", command=clear_chat)
btn1.pack(pady=10)

btn2 = ctk.CTkButton(sidebar, text="Help", command=lambda: add_ai("Use commands like wiki, calc, eq"))
btn2.pack(pady=10)

btn3 = ctk.CTkButton(sidebar, text="Exit", command=app.destroy)
btn3.pack(pady=10)

# ---------------- MAIN AREA ---------------- #

main_frame = ctk.CTkFrame(app)
main_frame.pack(side="right", fill="both", expand=True)

# STATUS LABEL

status_label = ctk.CTkLabel(main_frame, text="Checking...", font=("Arial", 14))
status_label.pack(pady=5)

threading.Thread(target=update_status, daemon=True).start()

# CHATBOX

chatbox = ctk.CTkTextbox(main_frame, width=780, height=500, font=("Consolas", 14))
chatbox.pack(padx=10, pady=10)

chatbox.configure(state="disabled")

# TEXT COLORS (tags)
chatbox.tag_config("user", foreground="#00BFFF")  # blue
chatbox.tag_config("ai", foreground="#00FF99")    # green

# ---------------- INPUT AREA ---------------- #

bottom = ctk.CTkFrame(main_frame)
bottom.pack(fill="x", padx=10, pady=10)

entry = ctk.CTkEntry(bottom, height=40, font=("Arial", 14))
entry.pack(side="left", fill="x", expand=True, padx=10, pady=10)

btn = ctk.CTkButton(bottom, text="Send", width=120, command=run)
btn.pack(side="right", padx=10)

app.bind("<Return>", lambda e: run())

# ---------------- RUN ---------------- #

app.mainloop()