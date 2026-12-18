import pytest

from app.core import config
from app.core.config import Settings
from app.db.session import database_url


def test_database_url_is_read_from_environment(monkeypatch, tmp_path):
    settings_file = tmp_path / "synthetic-settings.txt"
    settings_file.write_text("DATABASE_URL=postgresql+psycopg://test@localhost/from_file\n")
    monkeypatch.setattr(config, "ENV_FILE", settings_file)
    monkeypatch.setenv("DATABASE_URL", "postgresql+psycopg://test@127.0.0.1:5432/attendance_test")

    url = database_url(Settings.from_environment())

    assert url.drivername == "postgresql+psycopg"
    assert url.database == "attendance_test"


def test_invalid_database_url_is_not_in_error():
    sample = "invalid-fictitious-database-url"

    with pytest.raises(RuntimeError, match=r"DATABASE_URL is invalid\.") as error:
        database_url(Settings.model_validate({"database_url": sample}))

    assert sample not in str(error.value)


def test_database_url_falls_back_to_local_settings(monkeypatch, tmp_path):
    settings_file = tmp_path / "synthetic-settings.txt"
    settings_file.write_text("DATABASE_URL=postgresql+psycopg://test@localhost/from_file\n")
    monkeypatch.setattr(config, "ENV_FILE", settings_file)
    monkeypatch.delenv("DATABASE_URL", raising=False)

    assert database_url(Settings.from_environment()).database == "from_file"


def test_database_url_is_optional_without_local_settings(monkeypatch, tmp_path):
    monkeypatch.setattr(config, "ENV_FILE", tmp_path / "missing-settings.txt")
    monkeypatch.delenv("DATABASE_URL", raising=False)

    assert Settings.from_environment().database_url is None
