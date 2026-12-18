from os import getenv
from pathlib import Path

from dotenv import dotenv_values
from pydantic import BaseModel, SecretStr

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseModel):
    database_url: SecretStr | None = None

    @classmethod
    def from_environment(cls) -> "Settings":
        database_url = getenv("DATABASE_URL")
        if database_url is None:
            database_url = dotenv_values(ENV_FILE, interpolate=False).get("DATABASE_URL")
        return cls.model_validate({"database_url": database_url})
