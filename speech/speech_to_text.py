import speech_recognition as sr

class SpeechToText:

    def listen(self):

        recognizer = sr.Recognizer()

        with sr.Microphone() as source:

            print("Listening...")

            audio = recognizer.listen(source)

        try:

            text = recognizer.recognize_google(
                audio
            )

            print("You:", text)

            return text.lower()

        except Exception:

            return ""