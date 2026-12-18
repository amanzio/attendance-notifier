from typing import Annotated, Literal, Self
from uuid import UUID

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    HttpUrl,
    SecretStr,
    UrlConstraints,
    field_validator,
    model_validator,
)

Mode = Literal["on_site", "remote"]
Choice = Literal["on_site", "remote", "absent"]
Threshold = Annotated[int, Field(strict=True, ge=0, le=100)]
MeetingUrl = Annotated[HttpUrl, UrlConstraints(allowed_schemes=["https"])]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", hide_input_in_errors=True)


class Login(Input):
    email: str
    password: SecretStr


class StudentSummary(BaseModel):
    id: UUID
    first_name: str
    last_name: str


class Account(StudentSummary):
    email: str
    role: Literal["student", "trainer"]


class Session(BaseModel):
    id: UUID
    title: str
    starts_at: AwareDatetime
    ends_at: AwareDatetime
    trainer: StudentSummary
    location: str | None
    status: Literal["scheduled", "cancelled"]
    mode: Mode
    on_site_required: bool
    on_site_threshold_percent: Threshold
    declaration_deadline: AwareDatetime | None
    meeting_url: MeetingUrl | None
    mode_confirmed_at: AwareDatetime | None


class SessionPatch(Input):
    declaration_deadline: AwareDatetime | None = None
    meeting_url: MeetingUrl | None = None
    on_site_required: bool | None = None
    on_site_threshold_percent: Threshold | None = None

    @model_validator(mode="after")
    def reject_null_settings(self) -> Self:
        for name in self.model_fields_set & {"on_site_required", "on_site_threshold_percent"}:
            if getattr(self, name) is None:
                raise ValueError(f"{name} cannot be null")
        return self


class ModeDecision(Input):
    mode: Mode


class ParticipationInput(Input):
    choice: Choice
    absence_reason: str | None = Field(default=None, max_length=500)

    @field_validator("absence_reason", mode="before")
    @classmethod
    def normalize_reason(cls, value: object) -> object:
        return (value.strip() or None) if isinstance(value, str) else value

    @model_validator(mode="after")
    def validate_reason(self) -> Self:
        if self.absence_reason and self.choice != "absent":
            raise ValueError("A reason requires an absence")
        return self


class Participation(ParticipationInput):
    updated_at: AwareDatetime


class Statistics(BaseModel):
    on_site: int
    remote: int
    absent: int
    undeclared: int
    remote_response_rate_percent: float
    overall_on_site_rate_percent: float | None
    has_mode_responses: bool
    on_site_threshold_percent: Threshold
    below_threshold: bool


class RosterEntry(BaseModel):
    student: StudentSummary
    participation: Participation | None
    needs_review: bool


class Roster(BaseModel):
    students: list[RosterEntry]
    statistics: Statistics


class Notification(BaseModel):
    id: UUID
    session_id: UUID
    kind: Literal["mode_changed", "on_site_confirmed", "session_cancelled", "declaration_reminder"]
    created_at: AwareDatetime
    read_at: AwareDatetime | None
    mode: Mode | None


class EffectiveAttendanceInput(Input):
    choice: Choice


class EffectiveAttendance(EffectiveAttendanceInput):
    recorded_at: AwareDatetime


class AttendanceComparison(BaseModel):
    student: StudentSummary
    participation: Participation | None
    effective_attendance: EffectiveAttendance | None


class HistoryEntry(BaseModel):
    session: Session
    participation: Participation | None
    effective_attendance: EffectiveAttendance | None


class Page[T](BaseModel):
    items: list[T]
    next_offset: int | None
