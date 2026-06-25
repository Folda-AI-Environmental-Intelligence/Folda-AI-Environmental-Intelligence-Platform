from fastapi import APIRouter

from app.schemas.domain import ClassificationRequest, ClassificationResponse
from app.services.resource_iq import classify_material

router = APIRouter(prefix="/resource-iq", tags=["resource-iq"])


@router.post("/classify", response_model=ClassificationResponse)
def classify(payload: ClassificationRequest) -> ClassificationResponse:
    return classify_material(payload)
