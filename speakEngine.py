import edge_tts
import pygame
import uuid
import os
import asyncio
import time

# Initialize pygame mixer
pygame.init()
pygame.mixer.init()

async def speak(text):
    filename = f"voice_{uuid.uuid4()}.mp3"
    communicate = edge_tts.Communicate(text, voice="en-IN-PrabhatNeural", rate="+40%")
    await communicate.save(filename)

    try:
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)

        # Ensure music is stopped before trying to delete
        pygame.mixer.music.unload()

    except Exception as e:
        print(f"Playback error: {e}")
    finally:
        try:
            os.remove(filename)
        except Exception as e:
            print(f"Could not delete file: {e}")