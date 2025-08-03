import webbrowser
import asyncio
from datetime import datetime
from speakEngine import speak
import musicLibrary

def processCommand(command):
    command = command.lower()
    print(command)

    if "open google" in command:
        asyncio.run(speak("Opening Google"))
        webbrowser.open("https://google.com")

    elif "open youtube" in command:
        asyncio.run(speak("Opening YouTube"))
        webbrowser.open("https://youtube.com")

    elif "open spotify" in command:
        asyncio.run(speak("Opening Spotify"))
        webbrowser.open("https://spotify.com")

    elif "open instagram" in command:
        asyncio.run(speak("Opening Instagram"))
        webbrowser.open("https://instagram.com")

    elif command.startswith("play"):
        song = command.replace("play", "").strip()
        if song in musicLibrary.music:
            asyncio.run(speak(f"Playing {song}"))
            webbrowser.open(musicLibrary.music[song])
        else:
            asyncio.run(speak(f"I could not find the song {song}"))
# Time, Weather News

    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        asyncio.run(speak(f"The current time is {current_time}"))

    elif "weather" in command:
        asyncio.run(speak("Here is the current weather"))
        webbrowser.open("https://www.google.com/search?q=weather+in+my+location")

    elif "news" in command:
        asyncio.run(speak("Here are the latest news headlines"))
        webbrowser.open("https://news.google.com")

    elif command.startswith("search"):
        query = command.replace("search", "").strip()
        if query:
            asyncio.run(speak(f"Searching for {query}"))
            webbrowser.open(f"https://www.google.com/search?q={query}")
        else:
            asyncio.run(speak("What should I search for?"))