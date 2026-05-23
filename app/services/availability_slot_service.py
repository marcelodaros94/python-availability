from calendar import monthrange
from datetime import date

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.availability_slot import AvailabilitySlot
from app.schemas.availability_slot import (
    AvailabilitySlotCreate,
    AvailabilitySlotUpdate,
)


def get_slots_by_month(db: Session, year: int, month: int):
    last_day = monthrange(year, month)[1]

    start_date = date(year, month, 1)
    end_date = date(year, month, last_day)

    return (
        db.query(AvailabilitySlot)
        .filter(
            AvailabilitySlot.slot_date >= start_date,
            AvailabilitySlot.slot_date <= end_date,
        )
        .order_by(
            AvailabilitySlot.slot_date.asc(),
            AvailabilitySlot.start_time.asc(),
        )
        .all()
    )


def get_slot_by_id(db: Session, slot_id: int):
    slot = (
        db.query(AvailabilitySlot)
        .filter(AvailabilitySlot.id == slot_id)
        .first()
    )

    if not slot:
        raise HTTPException(status_code=404, detail="Availability slot not found")

    return slot


def create_slot(db: Session, payload: AvailabilitySlotCreate):
    slot = AvailabilitySlot(**payload.model_dump())

    db.add(slot)
    db.commit()
    db.refresh(slot)

    return slot


def update_slot(db: Session, slot_id: int, payload: AvailabilitySlotUpdate):
    slot = get_slot_by_id(db, slot_id)

    update_data = payload.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(slot, field, value)

    db.commit()
    db.refresh(slot)

    return slot


def delete_slot(db: Session, slot_id: int):
    slot = get_slot_by_id(db, slot_id)

    db.delete(slot)
    db.commit()

    return {
        "deleted": True,
        "id": slot_id,
    }