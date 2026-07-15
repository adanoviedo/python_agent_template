from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

    # ── Environment fields ─────────────────────────
    # Secrets / machine-specific. Loaded from .env or
    # real environment variables. No defaults on purpose.
    anthropic_api_key: str

    # ── Non-environment fields ─────────────────────
    # Behavioral config. Safe to commit, safe to read,
    # changed by editing code, not .env.
    model: str = "claude-sonnet-4-6"
    max_tokens: int = 4096
    max_loop_iterations: int = 10


settings = Settings()