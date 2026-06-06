from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_KEYS_STR = os.getenv("OPENAI_API_KEYS", "")
OPENAI_API_KEYS = [k.strip() for k in OPENAI_API_KEYS_STR.split(",") if k.strip()]

if OPENAI_API_KEY and not OPENAI_API_KEYS:
    OPENAI_API_KEYS = [OPENAI_API_KEY]