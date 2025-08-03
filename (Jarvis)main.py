import speech_recognition as sr
import asyncio
from speakEngine import speak
from commandHandler import processCommand

if __name__ == "__main__":
    asyncio.run(speak("Initializing Jarvis..."))
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    while True:
        try:
            print("Recognizing...")
            with mic as source:
                print("Listening...")
                recognizer.adjust_for_ambient_noise(source)
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)

            word = recognizer.recognize_google(audio)
            print("You said:", word)

            if word.lower() == "jarvis":
                asyncio.run(speak("Radhe Radhe sir"))
                with mic as source:
                    print("Jarvis Active...")
                    recognizer.adjust_for_ambient_noise(source)
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio)
                    processCommand(command)

        except Exception as e:
            print("Error:", e)
