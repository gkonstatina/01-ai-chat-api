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

    def generate_stream(self, message: str):
        try:
            response = chat(
                model=settings.ollama_model,
                messages=[
                    {
                        "role": "user",
                        "content": message,
                    }
                ],
                stream=True,
            )

            for chunk in response:
                yield chunk.message.content

        except Exception:
            yield "Sorry, I couldn't generate a response right now."