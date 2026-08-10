from app.providers.ollama_provider import OllamaProvider


class ChatService:

    def __init__(self):
        self.provider = OllamaProvider()

    def get_response(self, message: str) -> str:
        return self.provider.generate(message)

    def get_response_stream(self, message: str):
        return self.provider.generate_stream(message)