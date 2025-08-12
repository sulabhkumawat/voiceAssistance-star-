# greeter.py

import random
import pyttsx3

def say_greeting(app_name):
    greetings = {
        "chrome": [
            "Let's see what's happening in the world, master!",
            "Ah, diving into the chaos of the internet again, are we?",
            "Opening the portal to distractions, I see!"
        ],
        "code": [
            "Welcome back, master. Let's get this code done!",
            "Time to slay some bugs, senpai!",
            "Coding time! May your syntax be flawless!"
        ],
        "notepad": [
            "Back to basics, are we?",
            "Just some light note-taking, huh?",
            "Unleashing creativity, one text at a time!"
        ]
    }

    message_list = greetings.get(app_name.lower(), [
        f"Hello there! You opened {app_name}!"
    ])

    message = random.choice(message_list)
    _speak(message)

def _speak(message):
    print(f"[Greeting] {message}")
    engine = pyttsx3.init()
    engine.setProperty('rate', 180)

    voices = engine.getProperty('voices')

    # Try to choose a voice with a "Japanese" name (if installed)
    for voice in voices:
        if "japanese" in voice.name.lower() or "asia" in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break

    engine.say(message)
    engine.runAndWait()
