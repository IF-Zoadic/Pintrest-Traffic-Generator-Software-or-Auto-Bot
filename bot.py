import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import webbrowser
import pyautogui
import time
import random
from PIL import Image, ImageTk
import threading
import pygame
import json
import os
import subprocess

# Initialize pygame for sound effects
pygame.mixer.init()

# Global variables
running = False
user_agents = []
current_theme = "dark"

# Function to close all Chrome instances
def close_chrome():
    try:
        subprocess.run("taskkill /IM chrome.exe /F", shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        log_message("Closed all Chrome instances.")
        time.sleep(2)  # Increased delay to ensure Chrome is fully closed
    except Exception as e:
        log_message(f"Error closing Chrome: {e}")

# Function to open Chrome with a specific URL (visible mode, single tab)
def open_chrome_with_url(url):
    try:
        # Close any existing Chrome instances to ensure a fresh start
        close_chrome()
        # Use webbrowser to open the URL in a single tab
        webbrowser.open(url)
        log_message("Opened Chrome instance with a single tab (visible mode).")
        time.sleep(5)  # Wait for Chrome to open

        # Maximize the Chrome window to ensure visibility
        pyautogui.hotkey('win', 'up')
        time.sleep(1)
        # Click on a safe area to focus Chrome
        pyautogui.moveTo(100, 100, duration=0.5)  # Move slowly for visibility
        pyautogui.click()
        log_message("Chrome window maximized and focused.")
    except Exception as e:
        log_message(f"Error opening Chrome: {e}")

# Function to load user agents from file
def load_user_agents(file_path):
    global user_agents
    try:
        with open(file_path, "r") as file:
            user_agents = [line.strip() for line in file if line.strip()]
        log_message(f"Loaded {len(user_agents)} user agents.")
        messagebox.showinfo("Success", f"Loaded {len(user_agents)} user agents successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load user agents: {e}")

# Function to save settings
def save_settings():
    settings = {
        "pinterest_link": pinterest_link.get(),
        "time_to_spend": time_to_spend.get(),
        "num_visits": num_visits.get(),
        "delay_between_visits": delay_between_visits.get(),
        "scroll_speed": scroll_speed.get()
    }
    try:
        with open("settings.json", "w") as file:
            json.dump(settings, file)
        log_message("Settings saved.")
        messagebox.showinfo("Success", "Settings saved successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save settings: {e}")

# Function to load settings
def load_settings():
    try:
        with open("settings.json", "r") as file:
            settings = json.load(file)
            pinterest_link.set(settings.get("pinterest_link", ""))
            time_to_spend.set(settings.get("time_to_spend", ""))
            num_visits.set(settings.get("num_visits", ""))
            delay_between_visits.set(settings.get("delay_between_visits", ""))
            scroll_speed.set(settings.get("scroll_speed", "500"))
        log_message("Settings loaded.")
        messagebox.showinfo("Success", "Settings loaded successfully!")
    except FileNotFoundError:
        log_message("No saved settings found.")
        messagebox.showinfo("Info", "No saved settings found.")

# Function to log messages
def log_message(message):
    log_text.config(state="normal")
    log_text.insert(tk.END, f"{time.strftime('%H:%M:%S')} - {message}\n")
    log_text.config(state="disabled")
    log_text.see(tk.END)

# Function to toggle theme
def toggle_theme():
    global current_theme
    if current_theme == "dark":
        current_theme = "light"
        root.configure(bg="#ECF0F1")
        style.configure("TLabel", background="#ECF0F1", foreground="#2C3E50")
        main_frame.configure(style="Light.TFrame")
        log_text.configure(bg="#FFFFFF", fg="#2C3E50")
        theme_button.configure(text="Dark Theme")
    else:
        current_theme = "dark"
        root.configure(bg="#2C3E50")
        style.configure("TLabel", background="#2C3E50", foreground="#ECF0F1")
        main_frame.configure(style="Dark.TFrame")
        log_text.configure(bg="#34495E", fg="#ECF0F1")
        theme_button.configure(text="Light Theme")
    log_message(f"Switched to {current_theme} theme.")
    messagebox.showinfo("Theme", f"Switched to {current_theme} theme.")

# GUI Setup
root = tk.Tk()
root.title("Baba Rafay Automation")
root.geometry("700x600")
root.configure(bg="#2C3E50")

# Add a frame for 3D effect
style = ttk.Style()
style.configure("Dark.TFrame", background="#2C3E50")
style.configure("Light.TFrame", background="#ECF0F1")
style.configure("TLabel", background="#2C3E50", foreground="#ECF0F1", font=("Helvetica", 12))
style.configure("TButton", font=("Helvetica", 12, "bold"), padding=10)
style.configure("TEntry", font=("Helvetica", 12))

main_frame = ttk.Frame(root, padding="10", relief="raised", borderwidth=5, style="Dark.TFrame")
main_frame.pack(fill="both", expand=True)

# Title Label
title_label = ttk.Label(main_frame, text="Baba Rafay Automation", font=("Helvetica", 20, "bold"), foreground="#E74C3C")
title_label.pack(pady=10)

# Load and display an animated logo
try:
    logo_image = Image.open("logo.png")
    logo_image = logo_image.resize((100, 100), Image.Resampling.LANCZOS)
    logo_photo = ImageTk.PhotoImage(logo_image)
    logo_label = ttk.Label(main_frame, image=logo_photo, background="#2C3E50")
    logo_label.pack(pady=5)
except:
    logo_label = ttk.Label(main_frame, text="[Logo Here]", font=("Helvetica", 12), background="#2C3E50", foreground="#ECF0F1")
    logo_label.pack(pady=5)

# Variables to store user inputs
pinterest_link = tk.StringVar()
time_to_spend = tk.StringVar()
num_visits = tk.StringVar()
delay_between_visits = tk.StringVar()
scroll_speed = tk.StringVar(value="500")

# Input Fields
ttk.Label(main_frame, text="Pinterest Link:").pack(pady=5)
ttk.Entry(main_frame, textvariable=pinterest_link, width=50).pack(pady=5)

ttk.Label(main_frame, text="Time to Spend on Website (seconds):").pack(pady=5)
ttk.Entry(main_frame, textvariable=time_to_spend, width=20).pack(pady=5)

ttk.Label(main_frame, text="Number of Visits:").pack(pady=5)
ttk.Entry(main_frame, textvariable=num_visits, width=20).pack(pady=5)

ttk.Label(main_frame, text="Delay Between Visits (seconds):").pack(pady=5)
ttk.Entry(main_frame, textvariable=delay_between_visits, width=20).pack(pady=5)

ttk.Label(main_frame, text="Scroll Speed (higher = faster):").pack(pady=5)
ttk.Entry(main_frame, textvariable=scroll_speed, width=20).pack(pady=5)

# Progress Bar
progress = ttk.Progressbar(main_frame, length=300, mode="determinate")
progress.pack(pady=10)

# Log Window
log_frame = ttk.Frame(main_frame)
log_frame.pack(fill="both", expand=True, pady=10)
log_text = tk.Text(log_frame, height=5, width=50, bg="#34495E", fg="#ECF0F1", font=("Helvetica", 10))
log_text.pack(side="left", fill="both", expand=True)
log_text.config(state="disabled")
scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=log_text.yview)
scrollbar.pack(side="right", fill="y")
log_text.config(yscrollcommand=scrollbar.set)

# Function to import user agents
def import_user_agents():
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file_path:
        load_user_agents(file_path)

# Buttons Frame
button_frame = ttk.Frame(main_frame)
button_frame.pack(pady=10)

# Import User Agents Button
import_button = ttk.Button(button_frame, text="Import User Agents", command=import_user_agents)
import_button.pack(side="left", padx=5)

# Start and Stop Buttons
start_button = ttk.Button(button_frame, text="Start Automation", command=lambda: threading.Thread(target=start_automation).start())
start_button.pack(side="left", padx=5)

stop_button = ttk.Button(button_frame, text="Stop Automation", command=lambda: stop_automation())
stop_button.pack(side="left", padx=5)

# Save and Load Settings Buttons
save_button = ttk.Button(button_frame, text="Save Settings", command=save_settings)
save_button.pack(side="left", padx=5)

load_button = ttk.Button(button_frame, text="Load Settings", command=load_settings)
load_button.pack(side="left", padx=5)

# Theme Toggle Button
theme_button = ttk.Button(button_frame, text="Light Theme", command=toggle_theme)
theme_button.pack(side="left", padx=5)

# Automation Function
def start_automation():
    global running
    if running:
        messagebox.showinfo("Info", "Automation is already running!")
        return

    running = True
    start_button.config(state="disabled")  # Disable Start button while running
    stop_button.config(state="normal")    # Enable Stop button

    # Play start sound
    try:
        pygame.mixer.music.load("start.wav")
        pygame.mixer.music.play()
    except:
        log_message("Start sound not found.")

    # Get user inputs
    link = pinterest_link.get()
    try:
        spend_time = int(time_to_spend.get())
        visits = int(num_visits.get())
        delay = int(delay_between_visits.get())
        speed = int(scroll_speed.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers for time, visits, delay, and scroll speed!")
        running = False
        start_button.config(state="normal")
        stop_button.config(state="disabled")
        return

    if not link:
        messagebox.showerror("Error", "Please enter a Pinterest link!")
        running = False
        start_button.config(state="normal")
        stop_button.config(state="disabled")
        return

    if not user_agents:
        messagebox.showerror("Error", "Please import user agents first!")
        running = False
        start_button.config(state="normal")
        stop_button.config(state="disabled")
        return

    # PyAutoGUI settings
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0.5  # Slow down actions for visibility

    try:
        progress["maximum"] = visits
        for i in range(visits):
            if not running:
                break

            # Update progress bar
            progress["value"] = i + 1
            root.update()

            # Step 1: Select a random user agent
            user_agent = random.choice(user_agents)
            log_message(f"Using user agent: {user_agent}")

            # Step 2: Open a new Chrome instance with a single tab
            open_chrome_with_url(link)
            time.sleep(5)

            # Step  Ascertain that the browser is still in focus
            pyautogui.moveTo(100, 100, duration=0.5)
            pyautogui.click()
            time.sleep(1)

            # Step 3: Click on the new position (x=737, y=337) with random delay
            random_delay = random.uniform(0.5, 2.0)
            time.sleep(random_delay)
            pyautogui.moveTo(737, 337, duration=0.5)  # Updated position for click
            pyautogui.click()
            log_message("Clicked at position (x=737, y=337).")
            time.sleep(5)

            # Step 4: Scroll the website with user-defined speed
            for _ in range(3):
                pyautogui.scroll(-speed)
                time.sleep(0.5)
            for _ in range(3):
                pyautogui.scroll(speed)
                time.sleep(0.5)
            log_message("Scrolled the website.")

            # Step 5: Spend specified time on the website
            time.sleep(spend_time)

            # Step 6: Close all Chrome instances
            close_chrome()

            # Step 7: Delay before next visit
            if i < visits - 1:
                time.sleep(delay)

        if running:
            try:
                pygame.mixer.music.load("complete.wav")
                pygame.mixer.music.play()
            except:
                log_message("Completion sound not found.")
            messagebox.showinfo("Success", "Automation completed successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")
    finally:
        progress["value"] = 0
        close_chrome()  # Ensure Chrome is closed at the end
        running = False
        start_button.config(state="normal")
        stop_button.config(state="disabled")

# Function to stop automation
def stop_automation():
    global running
    if not running:
        messagebox.showinfo("Info", "No automation is running!")
        return

    running = False
    close_chrome()
    try:
        pygame.mixer.music.load("stop.wav")
        pygame.mixer.music.play()
    except:
        log_message("Stop sound not found.")
    log_message("Automation stopped.")
    start_button.config(state="normal")
    stop_button.config(state="disabled")

# Load settings on startup
load_settings()

# Run the GUI
root.mainloop()