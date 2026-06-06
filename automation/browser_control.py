import webbrowser
from urllib.parse import quote_plus


class BrowserControl:

    WEBSITES = {
        # Search & Google
        "google": "https://www.google.com",
        "gmail": "https://mail.google.com",
        "maps": "https://maps.google.com",  # Fixed URL
        "drive": "https://drive.google.com",
        "docs": "https://docs.google.com",
        "sheets": "https://sheets.google.com",
        "translate": "https://translate.google.com",
        "calendar": "https://calendar.google.com",
        # AI Platforms
        "chatgpt": "https://chatgpt.com",
        "gemini": "https://gemini.google.com",
        "claude": "https://claude.ai",
        "perplexity": "https://www.perplexity.ai",
        "huggingface": "https://huggingface.co",
        "kaggle": "https://www.kaggle.com",
        "ollama": "https://ollama.com",
        "openai": "https://platform.openai.com",
        "deepseek": "https://www.deepseek.com",  # Added
        "midjourney": "https://www.midjourney.com",  # Added
        # Social Media
        "instagram": "https://www.instagram.com",
        "facebook": "https://www.facebook.com",
        "twitter": "https://x.com",
        "linkedin": "https://www.linkedin.com",
        "reddit": "https://www.reddit.com",
        "pinterest": "https://www.pinterest.com",  # Added
        "tiktok": "https://www.tiktok.com",  # Added
        # Communication
        "whatsapp": "https://web.whatsapp.com",
        "telegram": "https://web.telegram.org",
        "discord": "https://discord.com/app",
        "zoom": "https://zoom.us",
        "google meet": "https://meet.google.com",
        "slack": "https://slack.com",  # Added
        "teams": "https://teams.microsoft.com",  # Added
        # Developer Platforms & Package Managers
        "github": "https://github.com",
        "gitlab": "https://gitlab.com",  # Added
        "bitbucket": "https://bitbucket.org",  # Added
        "stackoverflow": "https://stackoverflow.com",
        "leetcode": "https://leetcode.com",
        "geeksforgeeks": "https://www.geeksforgeeks.org",
        "hackerrank": "https://www.hackerrank.com",
        "codeforces": "https://codeforces.com",
        "pypi": "https://pypi.org",
        "npm": "https://www.npmjs.com",
        "docker hub": "https://hub.docker.com",  # Added
        # Developer Docs
        "mdn": "https://developer.mozilla.org",
        "w3schools": "https://www.w3schools.com",
        "devdocs": "https://devdocs.io",  # Added
        "python docs": "https://docs.python.org",  # Added
        # Tech News & Reading
        "hacker news": "https://news.ycombinator.com",  # Added
        "medium": "https://medium.com",  # Added
        "devto": "https://dev.to",  # Added
        "hashnode": "https://hashnode.com",  # Added
        # Learning
        "coursera": "https://www.coursera.org",
        "udemy": "https://www.udemy.com",
        "edx": "https://www.edx.org",
        "khan academy": "https://www.khanacademy.org",
        "freecodecamp": "https://www.freecodecamp.org",  # Added
        # Jobs
        "linkedin jobs": "https://www.linkedin.com/jobs",
        "naukri": "https://www.naukri.com",
        "indeed": "https://www.indeed.com",
        "glassdoor": "https://www.glassdoor.com",
        "wellfound": "https://wellfound.com",  # Added (Formerly AngelList)
        # Cloud & DevOps
        "aws": "https://aws.amazon.com",
        "azure": "https://azure.microsoft.com",
        "gcp": "https://cloud.google.com",
        "docker": "https://www.docker.com",
        "kubernetes": "https://kubernetes.io",
        "vercel": "https://vercel.com",  # Added
        "netlify": "https://www.netlify.com",  # Added
        "supabase": "https://supabase.com",  # Added
        "firebase": "https://firebase.google.com",  # Added
        # Design & UI
        "figma": "https://www.figma.com",  # Added
        "canva": "https://www.canva.com",  # Added
        "dribbble": "https://dribbble.com",  # Added
        "behance": "https://www.behance.net",  # Added
        # Finance
        "tradingview": "https://www.tradingview.com",
        "moneycontrol": "https://www.moneycontrol.com",
        "screener": "https://www.screener.in",
        "yahoo finance": "https://finance.yahoo.com",  # Added
        # Entertainment
        "youtube": "https://www.youtube.com",
        "netflix": "https://www.netflix.com",
        "spotify": "https://open.spotify.com",  # Fixed URL
        "prime video": "https://www.primevideo.com",
        "hotstar": "https://www.hotstar.com",
        "twitch": "https://www.twitch.tv",  # Added
        # Shopping
        "amazon": "https://www.amazon.in",
        "flipkart": "https://www.flipkart.com",
        "myntra": "https://www.myntra.com",
        "ebay": "https://www.ebay.com",  # Added
        # Productivity tools
        "notion": "https://www.notion.so",  # Added
        "trello": "https://trello.com",  # Added
        "linear": "https://linear.app",  # Added
        # Utilities & References
        "weather": "https://weather.com",
        "speedtest": "https://www.speedtest.net",
        "wikipedia": "https://en.wikipedia.org",  # Added
        "github gist": "https://gist.github.com",  # Added
    }

    # ==========================
    # Generic Website Opener
    # ==========================

    def open_site(self, site_name):
        site_name = site_name.lower().strip()
        if site_name in self.WEBSITES:
            webbrowser.open(self.WEBSITES[site_name])
            return True
        return False

    # ==========================
    # Generic URL Opener
    # ==========================

    def open_url(self, url):
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        webbrowser.open(url)

    # ==========================
    # Search Functions
    # ==========================

    def search_google(self, query):
        webbrowser.open(f"https://www.google.com/search?q={quote_plus(query)}")

    def search_youtube(self, query):
        webbrowser.open(
            f"https://www.youtube.com/results?search_query={quote_plus(query)}"
        )

    def search_github(self, query):
        webbrowser.open(f"https://github.com/search?q={quote_plus(query)}")

    def search_maps(self, location):
        # Fixed query format for Google Maps
        webbrowser.open(
            f"https://www.google.com/maps/search/{quote_plus(location)}"
        )

    def search_amazon(self, product):
        webbrowser.open(f"https://www.amazon.in/s?k={quote_plus(product)}")

    def search_flipkart(self, product):
        webbrowser.open(
            f"https://www.flipkart.com/search?q={quote_plus(product)}"
        )

    def search_leetcode(self, problem):
        webbrowser.open(
            f"https://leetcode.com/problemset/?search={quote_plus(problem)}"
        )

    def search_stackoverflow(self, query):
        webbrowser.open(
            f"https://stackoverflow.com/search?q={quote_plus(query)}"
        )

    def search_reddit(self, query):
        webbrowser.open(f"https://www.reddit.com/search/?q={quote_plus(query)}")

    def search_wikipedia(self, query):
        # Changed to a standard search index URL rather than a direct string-match slug
        webbrowser.open(
            f"https://en.wikipedia.org/w/index.php?search={quote_plus(query)}"
        )

    def search_huggingface(self, query):
        webbrowser.open(
            f"https://huggingface.co/models?search={quote_plus(query)}"
        )

    def search_kaggle(self, query):
        webbrowser.open(f"https://www.kaggle.com/search?q={quote_plus(query)}")

    def search_pypi(self, query):
        webbrowser.open(f"https://pypi.org/search/?q={quote_plus(query)}")

    def search_npm(self, query):
        webbrowser.open(f"https://www.npmjs.com/search?q={quote_plus(query)}")

    # --------------------------
    # Newly Added Search Engines
    # --------------------------

    def search_mdn(self, query):
        """Search Mozilla Developer Network for web docs."""
        webbrowser.open(
            f"https://developer.mozilla.org/en-US/search?q={quote_plus(query)}"
        )

    def search_dockerhub(self, query):
        """Search Docker Hub for containers."""
        webbrowser.open(f"https://hub.docker.com/search?q={quote_plus(query)}")

    def search_medium(self, query):
        """Search articles on Medium."""
        webbrowser.open(f"https://medium.com/search?q={quote_plus(query)}")

    def search_twitter(self, query):
        """Search posts on X (Twitter)."""
        webbrowser.open(f"https://x.com/search?q={quote_plus(query)}")

    # ==========================
    # Helper
    # ==========================

    def get_supported_sites(self):
        return sorted(self.WEBSITES.keys())

    def play_music_on_youtube(self, song_name):
        import pywhatkit
        try:
            pywhatkit.playonyt(song_name)
            return True
        except Exception as e:
            print("Error playing music:", e)
            return False