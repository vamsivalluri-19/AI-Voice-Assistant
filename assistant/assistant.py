from speech.speech_to_text import SpeechToText
from speech.text_to_speech import TextToSpeech
from assistant.orchestrator import Orchestrator


class Assistant:

    def __init__(self):
        self.stt = SpeechToText()
        self.tts = TextToSpeech()
        self.orchestrator = Orchestrator()

    def run(self):

        self.tts.speak("AI Assistant Started")

        while True:

            try:
                query = self.stt.listen()

                if not query:
                    continue

                print(f"User: {query}")

                if query.lower() in [
                    "exit",
                    "quit",
                    "stop",
                    "goodbye"
                ]:
                    self.tts.speak("Goodbye")
                    break

                response = self.orchestrator.process(query)

                print(f"Assistant: {response}")

                self.tts.speak(response)

            except KeyboardInterrupt:
                self.tts.speak("Shutting down")
                break

            except Exception as e:

                print("Error:", e)

                self.tts.speak(
                    "Sorry, something went wrong."
                )