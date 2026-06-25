from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.domain import ImpactEvent, ListingStatus, MaterialListing, PickupRequest, PickupStatus
from app.schemas.domain import ImpactSummary

router = APIRouter(prefix="/impact", tags=["impact"])


@router.get("/summary", response_model=ImpactSummary)
def impact_summary(db: Session = Depends(get_db)) -> ImpactSummary:
    totals = db.execute(
        select(
            func.coalesce(func.sum(ImpactEvent.material_recovered_kg), 0),
            func.coalesce(func.sum(ImpactEvent.landfill_diverted_kg), 0),
            func.coalesce(func.sum(ImpactEvent.co2e_saved_kg), 0),
            func.coalesce(func.sum(ImpactEvent.estimated_value_created), 0),
        )
    ).one()
    active_listings = db.scalar(
        select(func.count()).select_from(MaterialListing).where(MaterialListing.status == ListingStatus.available)
    ) or 0
    completed_pickups = db.scalar(
        select(func.count()).select_from(PickupRequest).where(PickupRequest.status == PickupStatus.completed)
    ) or 0

    return ImpactSummary(
        material_recovered_kg=float(totals[0]),
        landfill_diverted_kg=float(totals[1]),
        co2e_saved_kg=float(totals[2]),
        estimated_value_created=float(totals[3]),
        active_listings=active_listings,
        completed_pickups=completed_pickups,
    )
