import enum
import uuid
from datetime import datetime

from sqlalchemy import DateTime, Enum, Float, ForeignKey, Integer, JSON, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class OrganizationType(str, enum.Enum):
    sme = "sme"
    recovery_partner = "recovery_partner"
    admin = "admin"


class MaterialCategory(str, enum.Enum):
    organic = "organic"
    plastic = "plastic"
    paper_cardboard = "paper_cardboard"
    metal = "metal"
    glass = "glass"
    textile = "textile"
    wood = "wood"
    crop_residue = "crop_residue"
    mixed = "mixed"
    other = "other"


class MaterialCondition(str, enum.Enum):
    fresh = "fresh"
    stored = "stored"
    contaminated = "contaminated"
    processed = "processed"
    unknown = "unknown"


class ListingStatus(str, enum.Enum):
    draft = "draft"
    available = "available"
    matched = "matched"
    pickup_requested = "pickup_requested"
    recovered = "recovered"
    cancelled = "cancelled"


class PickupStatus(str, enum.Enum):
    requested = "requested"
    accepted = "accepted"
    in_transit = "in_transit"
    completed = "completed"
    cancelled = "cancelled"


class Organization(Base):
    __tablename__ = "organizations"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    organization_type: Mapped[OrganizationType] = mapped_column(Enum(OrganizationType), nullable=False)
    sector: Mapped[str | None] = mapped_column(String(120))
    location: Mapped[str | None] = mapped_column(String(255))
    latitude: Mapped[float | None] = mapped_column(Float)
    longitude: Mapped[float | None] = mapped_column(Float)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    users: Mapped[list["User"]] = relationship(back_populates="organization")
    listings: Mapped[list["MaterialListing"]] = relationship(back_populates="owner")


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    organization_id: Mapped[str | None] = mapped_column(ForeignKey("organizations.id"))
    full_name: Mapped[str] = mapped_column(String(160), nullable=False)
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True, index=True)
    role: Mapped[str] = mapped_column(String(60), default="member")
    preferred_language: Mapped[str] = mapped_column(String(12), default="en")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    organization: Mapped[Organization | None] = relationship(back_populates="users")


class MaterialListing(Base):
    __tablename__ = "material_listings"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    owner_id: Mapped[str | None] = mapped_column(ForeignKey("organizations.id"), index=True)
    title: Mapped[str] = mapped_column(String(160), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    category: Mapped[MaterialCategory] = mapped_column(Enum(MaterialCategory), default=MaterialCategory.other)
    condition: Mapped[MaterialCondition] = mapped_column(Enum(MaterialCondition), default=MaterialCondition.unknown)
    quantity: Mapped[float] = mapped_column(Float, default=0)
    unit: Mapped[str] = mapped_column(String(24), default="kg")
    pickup_address: Mapped[str | None] = mapped_column(String(255))
    status: Mapped[ListingStatus] = mapped_column(Enum(ListingStatus), default=ListingStatus.available)
    estimated_value_min: Mapped[float | None] = mapped_column(Float)
    estimated_value_max: Mapped[float | None] = mapped_column(Float)
    currency: Mapped[str] = mapped_column(String(8), default="NGN")
    image_url: Mapped[str | None] = mapped_column(String(500))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    owner: Mapped[Organization | None] = relationship(back_populates="listings")
    assessment: Mapped["AiAssessment | None"] = relationship(back_populates="listing", uselist=False)
    pickups: Mapped[list["PickupRequest"]] = relationship(back_populates="listing")
    matches: Mapped[list["PartnerMatch"]] = relationship(back_populates="listing")


class AiAssessment(Base):
    __tablename__ = "ai_assessments"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    listing_id: Mapped[str] = mapped_column(ForeignKey("material_listings.id"), nullable=False, unique=True)
    predicted_category: Mapped[str] = mapped_column(String(80), nullable=False)
    confidence: Mapped[float] = mapped_column(Float, default=0)
    contamination_risk: Mapped[str] = mapped_column(String(40), default="unknown")
    estimated_value_min: Mapped[float | None] = mapped_column(Float)
    estimated_value_max: Mapped[float | None] = mapped_column(Float)
    recommendation_summary: Mapped[str] = mapped_column(Text, nullable=False)
    raw_signals: Mapped[dict | None] = mapped_column(JSON)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    listing: Mapped[MaterialListing] = relationship(back_populates="assessment")
    pathways: Mapped[list["CircularPathway"]] = relationship(back_populates="assessment")


class CircularPathway(Base):
    __tablename__ = "circular_pathways"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    assessment_id: Mapped[str] = mapped_column(ForeignKey("ai_assessments.id"), nullable=False)
    pathway_type: Mapped[str] = mapped_column(String(80), nullable=False)
    priority: Mapped[int] = mapped_column(Integer, default=1)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    impact_label: Mapped[str] = mapped_column(String(120), default="landfill diversion")

    assessment: Mapped[AiAssessment] = relationship(back_populates="pathways")


class PickupRequest(Base):
    __tablename__ = "pickup_requests"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    listing_id: Mapped[str | None] = mapped_column(ForeignKey("material_listings.id"), index=True)
    requester_id: Mapped[str | None] = mapped_column(ForeignKey("organizations.id"), index=True)
    partner_id: Mapped[str | None] = mapped_column(ForeignKey("organizations.id"), index=True)
    status: Mapped[PickupStatus] = mapped_column(Enum(PickupStatus), default=PickupStatus.requested)
    requested_quantity: Mapped[float | None] = mapped_column(Float)
    pickup_window: Mapped[str | None] = mapped_column(String(120))
    logistics_note: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    listing: Mapped[MaterialListing | None] = relationship(back_populates="pickups")


class PartnerMatch(Base):
    __tablename__ = "partner_matches"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    listing_id: Mapped[str] = mapped_column(ForeignKey("material_listings.id"), nullable=False)
    partner_id: Mapped[str | None] = mapped_column(ForeignKey("organizations.id"))
    match_score: Mapped[float] = mapped_column(Float, default=0)
    reason: Mapped[str] = mapped_column(Text, nullable=False)
    distance_km: Mapped[float | None] = mapped_column(Float)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    listing: Mapped[MaterialListing] = relationship(back_populates="matches")


class ImpactEvent(Base):
    __tablename__ = "impact_events"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    organization_id: Mapped[str | None] = mapped_column(ForeignKey("organizations.id"), index=True)
    listing_id: Mapped[str | None] = mapped_column(ForeignKey("material_listings.id"), index=True)
    material_recovered_kg: Mapped[float] = mapped_column(Float, default=0)
    landfill_diverted_kg: Mapped[float] = mapped_column(Float, default=0)
    co2e_saved_kg: Mapped[float] = mapped_column(Float, default=0)
    estimated_value_created: Mapped[float] = mapped_column(Float, default=0)
    sdg_tags: Mapped[list[str] | None] = mapped_column(JSON)
    note: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
