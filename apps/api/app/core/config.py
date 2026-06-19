import os
from pathlib import Path

try:
    from pydantic_settings import BaseSettings, SettingsConfigDict
    HAS_PYDANTIC_SETTINGS = True
except ModuleNotFoundError:
    from pydantic import BaseModel

    HAS_PYDANTIC_SETTINGS = False

    class BaseSettings(BaseModel):
        def __init__(self, **data):
            env_data = {}
            for field_name, field in self.__class__.model_fields.items():
                value = os.getenv(field_name.upper())
                if value is None:
                    continue
                if field.annotation is int:
                    env_data[field_name] = int(value)
                elif field.annotation is list[str]:
                    env_data[field_name] = [item.strip() for item in value.split(",")]
                else:
                    env_data[field_name] = value
            env_data.update(data)
            super().__init__(**env_data)

    def SettingsConfigDict(**kwargs):
        return kwargs


API_DIR = Path(__file__).resolve().parents[2]
REPO_ROOT = Path(__file__).resolve().parents[4]


def _load_env_file(path: Path) -> None:
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


if not HAS_PYDANTIC_SETTINGS:
    for env_path in (REPO_ROOT / ".env", API_DIR / ".env", Path(".env")):
        _load_env_file(env_path)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(REPO_ROOT / ".env", API_DIR / ".env", ".env"),
        extra="ignore",
    )

    database_url: str = "postgresql+psycopg://etabs_ai:etabs_ai_dev@localhost:5432/etabs_ai"
    ai_provider: str = "mock"
    openai_api_key: str | None = None
    openai_model: str = "gpt-4.1-mini"
    anthropic_api_key: str | None = None
    anthropic_model: str = "claude-3-5-sonnet-latest"
    gemini_api_key: str | None = None
    gemini_model: str = "gemini-3.5-flash"
    vector_store: str = "pgvector"
    chroma_host: str = "localhost"
    chroma_port: int = 8001
    etabs_worker_mode: str = "mock"
    cors_origins: list[str] = ["http://localhost:3000"]


settings = Settings()
