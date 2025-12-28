import speech_recognition as sr
import pyttsx3
from state import state
from executor import open_app, close_app, type_text
from executor import send_whatsapp_message
from executor import execute_ai_step
from agent import ask_gemini


# ---------------- Voice ----------------
engine = pyttsx3.init()
def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# ---------------- Listen ----------------
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        audio = r.listen(source)
        try:
            return r.recognize_google(audio).lower()
        except:
            return ""

# ---------------- State ----------------
SLEEPING = True

speak("Jarvis is running. Say Hey Jarvis to wake me.")

while True:
    text = listen()
    if not text:
        continue

    print("Heard:", text)

    # ---------------- Sleep mode ----------------
    if SLEEPING:
        # Wake up
        if "jarvis" in text and ("hey" in text or "hi" in text):
            SLEEPING = False
            speak("I am awake. What can I do?")
        else:
            print("Sleeping...")
        continue

    # ---------------- Active mode ----------------
    # Sleep
    # ---- Follow-up handling ----
    if state["awaiting_input"] == "whatsapp_message":
        message = text
        send_whatsapp_message(state["last_contact"], message)
        speak("Message sent to " + state["last_contact"])
        state["awaiting_input"] = None
        continue

    # ---- Sleep ----
    if "jarvis" in text and ("bye" in text or "bhai" in text):
        SLEEPING = True
        speak("Going to sleep.")
        continue

    # ---- WhatsApp command ----
    if "send" in text and "message" in text:
        name = text.replace("send", "").replace("message", "").replace("to", "").strip()
        state["last_contact"] = name
        state["awaiting_input"] = "whatsapp_message"
        speak("What should I send to " + name + "?")
        continue

    # ----------- Open app -----------
    # If command is complex, use AI planner
    if "and" in text or "write" in text or "send" in text:
        steps = ask_gemini(text)
        for step in steps:
            execute_ai_step(step)
        continue

    # Simple open
    if text.startswith("open"):
        app = text.replace("open", "").strip()
        open_app(app)
        speak("Opening " + app)
        continue

    # ----------- Close app ----------
    if "close" in text:
        app = text.replace("close", "").strip()
        close_app(app)
        speak("Closing " + app)
        continue

    # ----------- Type ---------------
    if "type" in text:
        content = text.replace("type", "").strip()
        type_text(content)
        speak("Typed")
        continue

    # ---- AI reasoning ----
    steps = ask_gemini(text)

    if not steps:
        speak("I could not understand that.")
        continue

    for step in steps:
        print("AI:", step)
    execute_ai_step(step)

    for step in steps:
        print("AI:", step)
        # for now just speak
        speak(step)
