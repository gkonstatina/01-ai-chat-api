from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "AI Chat API"
    app_version: str = "1.0.0"

    ai_provider: str = "ollama"
    ollama_host: str = "http://localhost:11434"
    ollama_model: str = "llama3.2"

    debug: bool = True

    class Config:
        env_file = ".env"


settings = Settings()