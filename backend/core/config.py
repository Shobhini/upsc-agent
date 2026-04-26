from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    anthropic_api_key: str
    claude_model: str = "claude-sonnet-4-6"
    max_history_turns: int = 5

    class Config:
        env_file = ".env"


settings = Settings()
