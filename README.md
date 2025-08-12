🎙️ Voice Assistant Greeter
A fun, real-time voice-assisted greeter that monitors your running apps and welcomes you with playful, app-specific greetings!
Think of it as your digital butler with a sense of humor — always ready to say hello. 🤖😄

Features
👀 Real-time process monitoring: Detects when you open supported apps.

🎧 Voice greetings: Plays customized, witty messages for Chrome, VS Code, Notepad, and more.

🎤 Uses Google's Text-to-Speech (gTTS) and playsound to generate and play greetings.

🔧 Easily extendable to support more apps and greetings.

How It Works
The assistant continuously scans your active processes every 2 seconds. When it detects a new app from its known list, it triggers a random greeting associated with that app.
For example, launching Chrome might make it say:

"Let's see what's happening in the world, master!"

Installation
Clone the repository:

bash
Copy code
git clone https://github.com/sulabhkumawat/voiceAssistance-star-.git
Install dependencies:

bash
Copy code
pip install psutil gtts playsound
Note: Some platforms may require additional setup for audio playback to work smoothly.

Usage
Simply run the main script to start the assistant:

bash
Copy code
python main.py
The assistant will silently monitor your system and greet you whenever you open a supported app.

Press Ctrl+C to stop the assistant.

Supported Apps
Currently supports greetings for:

Chrome (chrome.exe)

VS Code (code.exe)

Notepad (notepad.exe)

How to Add More Apps
Add the new app’s executable name and its friendly key in the app_map dictionary inside main.py:

python
Copy code
app_map = {
    "chrome.exe": "chrome",
    "code.exe": "code",
    "notepad.exe": "notepad",
    "spotify.exe": "spotify",  # Example
}
Add corresponding greetings in the greetings dictionary in greeter.py:

python
Copy code
"spotify": [
    "Music time! Let's get in the groove!",
    "Master's playlist activated!",
    "Tunes incoming, master!"
],
Troubleshooting
If you don’t hear greetings, make sure your audio drivers are working.

For playsound, on some platforms, you may need to install additional libraries (like ffplay on Linux).

