class ChatService:

    def get_response(self, message: str) -> str:
        return f"You said: {message}"