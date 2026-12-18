from os import getenv

from pydantic import BaseModel, SecretStr


class Settings(BaseModel):
    database_url: SecretStr | None = None

    @classmethod
    def from_environment(cls) -> "Settings":
        return cls.model_validate({"database_url": getenv("DATABASE_URL")})
