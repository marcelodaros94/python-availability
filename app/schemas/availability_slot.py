from datetime import date, datetime, time
from typing import Literal

from pydantic import BaseModel, Field, field_validator


SlotStatus = Literal["available", "occupied"]


class AvailabilitySlotBase(BaseModel):
    slot_date: date
    start_time: time
    end_time: time
    status: SlotStatus = "available"
    notes: str | None = Field(default=None, max_length=255)

    @field_validator("end_time")
    @classmethod
    def validate_end_time(cls, end_time: time, info):
        start_time = info.data.get("start_time")

        if start_time and end_time <= start_time:
            raise ValueError("end_time must be greater than start_time")

        return end_time


class AvailabilitySlotCreate(AvailabilitySlotBase):
    pass


class AvailabilitySlotUpdate(BaseModel):
    slot_date: date | None = None
    start_time: time | None = None
    end_time: time | None = None
    status: SlotStatus | None = None
    notes: str | None = Field(default=None, max_length=255)


class AvailabilitySlotResponse(AvailabilitySlotBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }