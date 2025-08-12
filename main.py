# main.py

import psutil
import time
from greeter import say_greeting

known_processes = set()
app_map = {
    "chrome.exe": "chrome",
    "code.exe": "code",
    "notepad.exe": "notepad",
}

print("🔍 Greeting assistant is running...")

while True:
    try:
        current_processes = set(p.name() for p in psutil.process_iter())
        new_processes = current_processes - known_processes

        for proc in new_processes:
            app_key = proc.lower()
            if app_key in app_map:
                say_greeting(app_map[app_key])

        known_processes = current_processes
        time.sleep(2)

    except KeyboardInterrupt:
        print("\n👋 Exiting the greeting assistant.")
        break
