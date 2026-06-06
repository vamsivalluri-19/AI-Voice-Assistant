"""
Application Constants
"""

# ==========================================
# APP INFORMATION
# ==========================================

APP_NAME = "AI Voice Assistant"

APP_VERSION = "1.0.0"

ASSISTANT_NAME = "Jarvis"

WAKE_WORD = "hey jarvis"


# ==========================================
# AI SETTINGS
# ==========================================

DEFAULT_MODEL = "gpt-4o-mini"

MAX_CONTEXT_MESSAGES = 10

MAX_MEMORY_RESULTS = 5

TEMPERATURE = 0.7

MAX_TOKENS = 1000


# ==========================================
# MEMORY
# ==========================================

CHAT_HISTORY_FILE = (
    "memory/chats/conversation_history.json"
)

VECTOR_DB_PATH = (
    "memory/embeddings"
)

USER_PROFILE_PATH = (
    "memory/user_profiles"
)


# ==========================================
# DATABASE
# ==========================================

DATABASE_NAME = "assistant.db"

DATABASE_URL = (
    f"sqlite:///{DATABASE_NAME}"
)


# ==========================================
# EMAIL
# ==========================================

EMAIL_PROVIDER = "gmail"

SMTP_SERVER = "smtp.gmail.com"

SMTP_PORT = 587


# ==========================================
# WHATSAPP
# ==========================================

DEFAULT_COUNTRY_CODE = "+91"

WHATSAPP_WAIT_TIME = 15


# ==========================================
# FILE MANAGER
# ==========================================

DEFAULT_DOWNLOADS_FOLDER = (
    "downloads"
)

DEFAULT_DOCUMENTS_FOLDER = (
    "documents"
)

DEFAULT_UPLOAD_FOLDER = (
    "uploads"
)


# ==========================================
# LOGGING
# ==========================================

LOG_DIRECTORY = "logs"

LOG_FILE = "assistant.log"

LOG_LEVEL = "INFO"


# ==========================================
# SCHEDULER
# ==========================================

TASK_STORAGE_FILE = (
    "memory/scheduled_tasks.json"
)


# ==========================================
# SPEECH
# ==========================================

SPEECH_RATE = 180

SPEECH_VOLUME = 1.0

VOICE_LANGUAGE = "en-US"


# ==========================================
# WEATHER API
# ==========================================

WEATHER_BASE_URL = (
    "https://api.openweathermap.org/data/2.5/weather"
)


# ==========================================
# NEWS API
# ==========================================

NEWS_BASE_URL = (
    "https://newsapi.org/v2/top-headlines"
)


# ==========================================
# PDF CHAT
# ==========================================

PDF_CHUNK_SIZE = 1000

PDF_CHUNK_OVERLAP = 200


# ==========================================
# VISION
# ==========================================

FACE_DATASET_PATH = (
    "vision/datasets/faces"
)

SCREENSHOT_PATH = (
    "vision/screenshots"
)


# ==========================================
# GUI
# ==========================================

WINDOW_WIDTH = 1200

WINDOW_HEIGHT = 800

CHAT_FONT_SIZE = 12


# ==========================================
# COMMANDS
# ==========================================

EXIT_COMMANDS = [
    "exit",
    "quit",
    "stop",
    "goodbye"
]

OPEN_GOOGLE_COMMANDS = [
    "open google",
    "launch google"
]

OPEN_YOUTUBE_COMMANDS = [
    "open youtube",
    "launch youtube"
]

OPEN_NOTEPAD_COMMANDS = [
    "open notepad"
]

OPEN_CALCULATOR_COMMANDS = [
    "open calculator"
]


# ==========================================
# RESPONSE MESSAGES
# ==========================================

WELCOME_MESSAGE = (
    "Hello. I am your AI assistant. "
    "How can I help you today?"
)

GOODBYE_MESSAGE = (
    "Goodbye. Have a great day."
)

ERROR_MESSAGE = (
    "Sorry, I couldn't process that request."
)

LISTENING_MESSAGE = (
    "Listening..."
)

THINKING_MESSAGE = (
    "Thinking..."
)