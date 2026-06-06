class CommandRouter:

    def route(self, query):

        query = query.lower().strip()

        # Search Commands
        if query.startswith("search google"):
            return "SEARCH_GOOGLE"

        elif query.startswith("search youtube"):
            return "SEARCH_YOUTUBE"

        # Websites
        elif "google" in query:
            return "GOOGLE"

        elif "youtube" in query:
            return "YOUTUBE"

        elif "whatsapp" in query:
            return "WHATSAPP"

        elif "gmail" in query or "email" in query:
            return "GMAIL"

        elif "linkedin" in query:
            return "LINKEDIN"

        elif "github" in query:
            return "GITHUB"

        elif "instagram" in query:
            return "INSTAGRAM"

        elif "facebook" in query:
            return "FACEBOOK"

        elif "twitter" in query:
            return "TWITTER"

        elif "chatgpt" in query:
            return "CHATGPT"

        elif "weather" in query:
            return "WEATHER"

        elif "maps" in query:
            return "MAPS"

        elif "amazon" in query:
            return "AMAZON"

        elif "flipkart" in query:
            return "FLIPKART"

        elif "netflix" in query:
            return "NETFLIX"

        elif "spotify" in query:
            return "SPOTIFY"

        elif "reddit" in query:
            return "REDDIT"

        elif "leetcode" in query:
            return "LEETCODE"

        elif "geeksforgeeks" in query:
            return "GFG"

        elif "hackerrank" in query:
            return "HACKERRANK"

        elif "stackoverflow" in query:
            return "STACKOVERFLOW"

        # Desktop Apps
        elif "notepad" in query:
            return "NOTEPAD"

        elif "calculator" in query:
            return "CALCULATOR"

        elif "paint" in query:
            return "PAINT"

        elif "cmd" in query:
            return "CMD"

        elif "powershell" in query:
            return "POWERSHELL"

        elif "file explorer" in query:
            return "EXPLORER"

        elif "task manager" in query:
            return "TASK_MANAGER"

        elif "vs code" in query:
            return "VSCODE"

        # File Operations
        elif "create folder" in query:
            return "CREATE_FOLDER"

        elif "delete file" in query:
            return "DELETE_FILE"

        elif "open downloads" in query:
            return "DOWNLOADS"

        elif "open documents" in query:
            return "DOCUMENTS"

        # Media
        elif "play music" in query:
            return "PLAY_MUSIC"

        elif "pause music" in query:
            return "PAUSE_MUSIC"

        elif "next song" in query:
            return "NEXT_SONG"

        elif "previous song" in query:
            return "PREVIOUS_SONG"

        # System
        elif "shutdown" in query:
            return "SHUTDOWN"

        elif "restart" in query:
            return "RESTART"

        elif "lock computer" in query:
            return "LOCK"

        elif "sleep computer" in query:
            return "SLEEP"

        elif "take screenshot" in query:
            return "SCREENSHOT"

        # Time & Date
        elif "what time" in query:
            return "TIME"

        elif "what date" in query:
            return "DATE"

        # AI Features
        elif "summarize" in query:
            return "SUMMARIZE"

        elif "translate" in query:
            return "TRANSLATE"

        return "AI"