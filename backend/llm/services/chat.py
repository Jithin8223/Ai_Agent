from .ollama_service import OllamaClient


class ChatService:

    def __init__(self):
        self.client = OllamaClient()

    def ask(self, message):
        return self.client.chat(message)