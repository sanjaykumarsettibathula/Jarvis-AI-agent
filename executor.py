import subprocess
import pyautogui
import webbrowser
import time
from state import state


def open_app(app):
    app_map = {
        "notepad": "notepad",
        "chrome": "chrome",
        "explorer": "explorer",
        "whatsapp": "whatsapp"
    }
    app = app_map.get(app, app)

    try:
        subprocess.Popen(f'start {app}:', shell=True)
    except:
        subprocess.Popen(app)

    state["active_app"] = app
    time.sleep(3)

def close_app(app):
    kill_map = {
        "notepad": "notepad.exe",
        "chrome": "chrome.exe",
        "whatsapp": "WhatsApp.exe"
    }
    exe = kill_map.get(app, app)
    subprocess.Popen(f"taskkill /f /im {exe}", shell=True)

def switch_to_app(app):
    pyautogui.hotkey("alt", "tab")
    state["active_app"] = app

def type_text(text):
    pyautogui.write(text)


def send_whatsapp_message(name, message):
    open_app("whatsapp")
    time.sleep(8)

    pyautogui.hotkey("ctrl", "f")
    time.sleep(1)
    pyautogui.write(name)
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(2)

    pyautogui.write(message)
    pyautogui.press("enter")



def execute_ai_step(step):
    step = step.strip()

    if step.startswith("OPEN_APP"):
        app = step.split("(")[1].replace(")", "")
        open_app(app)

    elif step.startswith("CLOSE_APP"):
        app = step.split("(")[1].replace(")", "")
        close_app(app)

    elif step.startswith("TYPE"):
        text = step.split("(")[1].replace(")", "")
        type_text(text)

    elif step.startswith("SEND_WHATSAPP"):
        inside = step.split("(")[1].replace(")", "")
        name, message = inside.split(",",1)
        send_whatsapp_message(name.strip(), message.strip())
