from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class CallStatus(str, Enum):
    INITIATED = "initiated"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    NO_ANSWER = "no_answer"


class ResolutionStatus(str, Enum):
    RESOLVED = "resolved"
    ESCALATED = "escalated"
    CALLBACK_REQUESTED = "callback_requested"
    DROPPED = "dropped"


class InteractionRecord(BaseModel):
    call_sid: str
    caller_number: str
    caller_name: str | None = None
    room_name: str
    start_time: datetime = Field(default_factory=datetime.utcnow)
    end_time: datetime | None = None
    duration_seconds: int | None = None
    transcript: str | None = None
    intent: str | None = None
    resolution_status: ResolutionStatus = ResolutionStatus.DROPPED
    agent_notes: str | None = None


class HealthResponse(BaseModel):
    status: str
    environment: str
    version: str = "1.0.0"


class ErrorResponse(BaseModel):
    error: str
    detail: str | None = None
