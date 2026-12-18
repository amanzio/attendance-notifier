import pytest
from pydantic import ValidationError

from app.schemas.contracts import ParticipationInput, SessionPatch


def test_optional_reason_is_normalized():
    assert ParticipationInput(choice="absent", absence_reason="  ").absence_reason is None
    with pytest.raises(ValidationError):
        ParticipationInput(choice="remote", absence_reason="example")


def test_patch_distinguishes_clear_from_omission():
    assert SessionPatch(meeting_url=None).model_dump(exclude_unset=True) == {"meeting_url": None}


@pytest.mark.parametrize(
    "data",
    [
        {"meeting_url": "http://example.org"},
        {"on_site_threshold_percent": 101},
        {"on_site_required": None},
        {"trainer_id": "other"},
    ],
)
def test_invalid_session_changes(data):
    with pytest.raises(ValidationError):
        SessionPatch.model_validate(data)
