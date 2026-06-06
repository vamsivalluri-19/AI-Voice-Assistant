import json
import os
from datetime import datetime


class ConversationManager:
    """
    Manages chat history and conversation context.
    """

    def __init__(
        self,
        history_file="memory/chats/conversation_history.json",
        max_context_messages=10
    ):
        self.history_file = history_file
        self.max_context_messages = max_context_messages

        os.makedirs(
            os.path.dirname(history_file),
            exist_ok=True
        )

        if not os.path.exists(history_file):
            with open(history_file, "w") as f:
                json.dump([], f)

    def _load_history(self):
        try:
            with open(self.history_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []

    def _save_history(self, history):
        with open(
            self.history_file,
            "w",
            encoding="utf-8"
        ) as f:
            json.dump(
                history,
                f,
                indent=4,
                ensure_ascii=False
            )

    def add_message(
        self,
        role,
        content
    ):
        """
        role = user | assistant | system
        """

        history = self._load_history()

        history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })

        self._save_history(history)

    def add_conversation(
        self,
        user_message,
        assistant_response
    ):
        self.add_message(
            "user",
            user_message
        )

        self.add_message(
            "assistant",
            assistant_response
        )

    def get_recent_messages(self):
        """
        Returns recent messages for LLM context
        """

        history = self._load_history()

        return history[
            -self.max_context_messages:
        ]

    def build_context(self):
        """
        Converts stored history into
        OpenAI message format
        """

        messages = []

        recent_messages = self.get_recent_messages()

        for msg in recent_messages:

            messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })

        return messages

    def clear_history(self):
        self._save_history([])

    def get_total_messages(self):
        history = self._load_history()

        return len(history)

    def get_last_user_message(self):
        history = self._load_history()

        for msg in reversed(history):

            if msg["role"] == "user":
                return msg["content"]

        return None

    def get_last_assistant_message(self):
        history = self._load_history()

        for msg in reversed(history):

            if msg["role"] == "assistant":
                return msg["content"]

        return None

    def search_conversations(
        self,
        keyword
    ):
        history = self._load_history()

        results = []

        for msg in history:

            if keyword.lower() in msg[
                "content"
            ].lower():

                results.append(msg)

        return results