from ai.llm_service import LLMService
from ai.memory_services import MemoryService

from automation.browser_control import BrowserControl
from automation.desktop_control import DesktopControl

from assistant.command_router import CommandRouter


class Orchestrator:

    def __init__(self):

        self.router = CommandRouter()
        self.ai = LLMService()
        self.memory = MemoryService()

        self.browser = BrowserControl()
        self.desktop = DesktopControl()

    def process(self, query):

        action = self.router.route(query)

        websites = [
            "GOOGLE", "YOUTUBE", "WHATSAPP", "GMAIL", "LINKEDIN", "GITHUB", 
            "INSTAGRAM", "FACEBOOK", "TWITTER", "CHATGPT", "WEATHER", "MAPS", 
            "AMAZON", "FLIPKART", "NETFLIX", "SPOTIFY", "REDDIT", "LEETCODE", 
            "GFG", "HACKERRANK", "STACKOVERFLOW"
        ]
        if action in websites:
            site_name = action.lower()
            if action == "GFG": site_name = "geeksforgeeks"
            self.browser.open_site(site_name)
            return f"Opening {site_name.capitalize()}"

        desktop_apps = [
            "NOTEPAD", "CALCULATOR", "PAINT", "CMD", "POWERSHELL", 
            "EXPLORER", "TASK_MANAGER", "VSCODE"
        ]
        if action in desktop_apps:
            self.desktop.open_app(action.lower())
            return f"Opening {action.capitalize()}"

        if action.startswith("SEARCH_"):
            search_query = query.lower().replace("search", "").replace(action.split("_")[1].lower(), "").strip()
            if action == "SEARCH_GOOGLE":
                self.browser.search_google(search_query)
            elif action == "SEARCH_YOUTUBE":
                self.browser.search_youtube(search_query)
            return f"Searching for {search_query}"

        system_commands = ["SHUTDOWN", "RESTART", "LOCK", "SLEEP"]
        if action in system_commands:
            self.desktop.system_command(action.lower())
            return f"Executing {action.lower()}"

        if action == "TIME":
            from datetime import datetime
            return f"The time is {datetime.now().strftime('%I:%M %p')}"

        if action == "DATE":
            from datetime import datetime
            return f"Today is {datetime.now().strftime('%B %d, %Y')}"

        if action == "SCREENSHOT":
            filename = self.desktop.take_screenshot()
            return f"Screenshot saved as {filename}"

        if action == "PLAY_MUSIC":
            song = query.lower().replace("play music", "").replace("play", "").strip()
            if not song:
                return "What song would you like me to play?"
            self.browser.play_music_on_youtube(song)
            return f"Playing {song} on YouTube"

        if action == "SUMMARIZE":
            import wikipedia
            topic = query.lower().replace("summarize", "").replace("what is", "").replace("who is", "").strip()
            if not topic:
                return "What would you like me to summarize?"
            try:
                summary = wikipedia.summary(topic, sentences=2)
                return summary
            except wikipedia.exceptions.DisambiguationError as e:
                return f"There are multiple topics for {topic}. Please be more specific."
            except wikipedia.exceptions.PageError:
                return f"I couldn't find any information on {topic}."
            except Exception as e:
                return "I ran into an error while summarizing."

        answer = self.ai.generate(query)

        self.memory.save_memory(
            query,
            answer
        )

        return answer