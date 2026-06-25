from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.domain import PickupRequest
from app.schemas.domain import PickupRequestCreate, PickupRequestRead, PickupStatusUpdate

router = APIRouter(prefix="/vecta", tags=["vecta"])


@router.get("/pickups", response_model=list[PickupRequestRead])
def list_pickups(db: Session = Depends(get_db)) -> list[PickupRequest]:
    return list(db.scalars(select(PickupRequest).order_by(PickupRequest.created_at.desc())).all())


@router.post("/pickups", response_model=PickupRequestRead, status_code=status.HTTP_201_CREATED)
def create_pickup(payload: PickupRequestCreate, db: Session = Depends(get_db)) -> PickupRequest:
    pickup = PickupRequest(**payload.model_dump())
    db.add(pickup)
    db.commit()
    db.refresh(pickup)
    return pickup


@router.patch("/pickups/{pickup_id}/status", response_model=PickupRequestRead)
def update_pickup_status(pickup_id: str, payload: PickupStatusUpdate, db: Session = Depends(get_db)) -> PickupRequest:
    pickup = db.get(PickupRequest, pickup_id)
    if not pickup:
        raise HTTPException(status_code=404, detail="Pickup request not found")
    pickup.status = payload.status
    db.commit()
    db.refresh(pickup)
    return pickup
