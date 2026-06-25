from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.domain import MaterialListing
from app.schemas.domain import ClassificationRequest, MaterialListingCreate, MaterialListingRead
from app.services.resource_iq import classify_material

router = APIRouter(prefix="/knode", tags=["knode"])


@router.get("/listings", response_model=list[MaterialListingRead])
def list_materials(db: Session = Depends(get_db)) -> list[MaterialListing]:
    return list(db.scalars(select(MaterialListing).order_by(MaterialListing.created_at.desc())).all())


@router.post("/listings", response_model=MaterialListingRead, status_code=status.HTTP_201_CREATED)
def create_listing(payload: MaterialListingCreate, db: Session = Depends(get_db)) -> MaterialListing:
    recommendation = classify_material(
        ClassificationRequest(
            description=payload.description or payload.title,
            category_hint=payload.category,
            condition=payload.condition,
            quantity=payload.quantity,
            location=payload.pickup_address,
        )
    )
    listing = MaterialListing(
        owner_id=payload.owner_id,
        title=payload.title,
        description=payload.description,
        category=payload.category,
        condition=payload.condition,
        quantity=payload.quantity,
        unit=payload.unit,
        pickup_address=payload.pickup_address,
        image_url=payload.image_url,
        estimated_value_min=recommendation.estimated_value_min,
        estimated_value_max=recommendation.estimated_value_max,
        currency=recommendation.currency,
    )
    db.add(listing)
    db.commit()
    db.refresh(listing)
    return listing


@router.get("/listings/{listing_id}", response_model=MaterialListingRead)
def get_listing(listing_id: str, db: Session = Depends(get_db)) -> MaterialListing:
    listing = db.get(MaterialListing, listing_id)
    if not listing:
        raise HTTPException(status_code=404, detail="Listing not found")
    return listing
