import pytest

from app.core.config import Settings
from app.db.session import database_url


def test_database_url_is_read_from_environment(monkeypatch):
    monkeypatch.setenv(
        "DATABASE_URL", "postgresql+psycopg://test@127.0.0.1:5432/attendance_test"
    )

    url = database_url(Settings.from_environment())

    assert url.drivername == "postgresql+psycopg"
    assert url.database == "attendance_test"


def test_invalid_database_url_is_not_in_error():
    sample = "invalid-fictitious-database-url"

    with pytest.raises(RuntimeError, match=r"DATABASE_URL is invalid\.") as error:
        database_url(Settings.model_validate({"database_url": sample}))

    assert sample not in str(error.value)
