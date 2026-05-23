from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.availability_slot import (
    AvailabilitySlotCreate,
    AvailabilitySlotResponse,
    AvailabilitySlotUpdate,
)
from app.services.availability_slot_service import (
    create_slot,
    delete_slot,
    get_slot_by_id,
    get_slots_by_month,
    update_slot,
)


router = APIRouter(
    prefix="/availability-slots",
    tags=["availability slots"],
)


@router.get("/", response_model=list[AvailabilitySlotResponse])
def list_slots_by_month(
    year: int = Query(..., ge=2000, le=2100),
    month: int = Query(..., ge=1, le=12),
    db: Session = Depends(get_db),
):
    return get_slots_by_month(db, year, month)


@router.get("/{slot_id}", response_model=AvailabilitySlotResponse)
def get_slot(
    slot_id: int,
    db: Session = Depends(get_db),
):
    return get_slot_by_id(db, slot_id)


@router.post("/", response_model=AvailabilitySlotResponse, status_code=201)
def create_availability_slot(
    payload: AvailabilitySlotCreate,
    db: Session = Depends(get_db),
):
    return create_slot(db, payload)


@router.patch("/{slot_id}", response_model=AvailabilitySlotResponse)
def update_availability_slot(
    slot_id: int,
    payload: AvailabilitySlotUpdate,
    db: Session = Depends(get_db),
):
    return update_slot(db, slot_id, payload)


@router.delete("/{slot_id}")
def delete_availability_slot(
    slot_id: int,
    db: Session = Depends(get_db),
):
    return delete_slot(db, slot_id)