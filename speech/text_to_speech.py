import os
import pygame
from gtts import gTTS

class TextToSpeech:

    def __init__(self):
        pygame.mixer.init()

    def speak(self, text):
        print("Assistant:", text)
        try:
            tts = gTTS(text=text, lang='en')
            filename = "temp_audio.mp3"
            tts.save(filename)
            
            pygame.mixer.music.load(filename)
            pygame.mixer.music.play()
            
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
                
            pygame.mixer.music.unload()
            os.remove(filename)
        except Exception as e:
            print("Speech error:", e)