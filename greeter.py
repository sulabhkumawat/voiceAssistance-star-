# greeter.py

import random
from gtts import gTTS
from playsound import playsound
import os
import tempfile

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
        ],
        "photoshop": [
            "Let's make some art, master!",
            "Time to unleash your creativity!",
            "Pixels beware, here comes the master!"
        ],
        "spotify": [
            "Music time! Let's get in the groove!",
            "Master's playlist activated!",
            "Tunes incoming, master!"
        ],
    }

    message_list = greetings.get(app_name.lower(), [
        f"Hello there! You opened {app_name}!"
    ])

    message = random.choice(message_list)
    _speak(message)

def _speak(text):
    print(f"[Greeting] {text}")
    tts = gTTS(text=text, lang="en", tld="co.uk")  # You can try 'com.au', 'co.in', etc. for accents

    # Save to a temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
        temp_path = fp.name
        tts.save(temp_path)

    playsound(temp_path)
    os.remove(temp_path)
