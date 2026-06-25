from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.models.domain import ListingStatus, MaterialCategory, MaterialCondition, PickupStatus


class HealthResponse(BaseModel):
    status: str
    service: str
    engines: list[str]


class OrganizationCreate(BaseModel):
    name: str
    organization_type: str = "sme"
    sector: str | None = None
    location: str | None = None
    latitude: float | None = None
    longitude: float | None = None


class OrganizationRead(OrganizationCreate):
    id: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class MaterialListingCreate(BaseModel):
    title: str
    description: str | None = None
    category: MaterialCategory = MaterialCategory.other
    condition: MaterialCondition = MaterialCondition.unknown
    quantity: float = Field(default=0, ge=0)
    unit: str = "kg"
    pickup_address: str | None = None
    owner_id: str | None = None
    image_url: str | None = None


class MaterialListingRead(BaseModel):
    id: str
    title: str
    description: str | None
    category: MaterialCategory
    condition: MaterialCondition
    quantity: float
    unit: str
    pickup_address: str | None
    status: ListingStatus
    estimated_value_min: float | None
    estimated_value_max: float | None
    currency: str
    image_url: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ClassificationRequest(BaseModel):
    description: str = ""
    category_hint: MaterialCategory | None = None
    condition: MaterialCondition = MaterialCondition.unknown
    quantity: float = Field(default=0, ge=0)
    location: str | None = None


class CircularPathwayRead(BaseModel):
    pathway_type: str
    priority: int
    description: str
    impact_label: str


class ClassificationResponse(BaseModel):
    engine: str = "ReSourceIQ"
    circular_engine: str = "Upura"
    predicted_category: str
    confidence: float
    contamination_risk: str
    estimated_value_min: float
    estimated_value_max: float
    currency: str = "NGN"
    recommendation_summary: str
    pathways: list[CircularPathwayRead]
    signals: dict[str, Any]


class PickupRequestCreate(BaseModel):
    listing_id: str | None = None
    requester_id: str | None = None
    partner_id: str | None = None
    requested_quantity: float | None = None
    pickup_window: str | None = None
    logistics_note: str | None = None


class PickupRequestRead(BaseModel):
    id: str
    listing_id: str | None
    requester_id: str | None
    partner_id: str | None
    status: PickupStatus
    requested_quantity: float | None
    pickup_window: str | None
    logistics_note: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PickupStatusUpdate(BaseModel):
    status: PickupStatus


class ImpactSummary(BaseModel):
    engine: str = "Folda Impact"
    sdg_focus: str = "SDG 15 - Life on Land"
    material_recovered_kg: float
    landfill_diverted_kg: float
    co2e_saved_kg: float
    estimated_value_created: float
    active_listings: int
    completed_pickups: int
