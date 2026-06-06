from openai import OpenAI, APIError, AuthenticationError, RateLimitError
from config.settings import OPENAI_API_KEYS

class LLMService:
    def __init__(self):
        self.keys = OPENAI_API_KEYS
        self.current_key_index = 0
        if self.keys:
            self.client = OpenAI(api_key=self.keys[self.current_key_index])
        else:
            self.client = None

    def _rotate_key(self):
        if not self.keys:
            return False
        self.current_key_index = (self.current_key_index + 1) % len(self.keys)
        self.client = OpenAI(api_key=self.keys[self.current_key_index])
        return True

    def generate(self, prompt):
        if not self.client:
            return "Error: No OpenAI API keys found."
            
        attempts = 0
        while attempts < len(self.keys):
            try:
                response = self.client.chat.completions.create(
                    model="gpt-4o",
                    messages=[
                        {
                            "role":"user",
                            "content":prompt
                        }
                    ]
                )
                return response.choices[0].message.content
            except (AuthenticationError, RateLimitError, APIError) as e:
                print(f"Key failed: {e}. Rotating key...")
                attempts += 1
                if not self._rotate_key():
                    break
                    
        return "Sorry, I am unable to connect to the AI service at the moment due to key failures."