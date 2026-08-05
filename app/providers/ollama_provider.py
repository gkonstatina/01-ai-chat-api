from ollama import chat

from app.core.config import settings


class OllamaProvider:

    def generate(self, message: str) -> str:
        response = chat(
            model=settings.ollama_model,
            messages=[
                {
                    "role": "user",
                    "content": message,
                }
            ],
        )

        return response.message.content