from app.models.domain import MaterialCategory, MaterialCondition
from app.schemas.domain import CircularPathwayRead, ClassificationRequest, ClassificationResponse

CATEGORY_KEYWORDS = {
    MaterialCategory.organic: ["food", "rice", "peel", "vegetable", "fruit", "compost", "organic"],
    MaterialCategory.plastic: ["plastic", "bottle", "nylon", "packaging", "sachet"],
    MaterialCategory.paper_cardboard: ["paper", "cardboard", "carton", "box"],
    MaterialCategory.metal: ["metal", "aluminium", "can", "steel", "scrap"],
    MaterialCategory.glass: ["glass", "jar", "bottle"],
    MaterialCategory.textile: ["textile", "fabric", "cloth", "offcut", "fashion"],
    MaterialCategory.wood: ["wood", "sawdust", "timber", "carpentry"],
    MaterialCategory.crop_residue: ["husk", "stalk", "chaff", "crop", "cassava", "maize"],
}

BASE_VALUE_PER_KG = {
    MaterialCategory.organic: (30, 80),
    MaterialCategory.plastic: (90, 180),
    MaterialCategory.paper_cardboard: (45, 100),
    MaterialCategory.metal: (250, 700),
    MaterialCategory.glass: (40, 120),
    MaterialCategory.textile: (70, 180),
    MaterialCategory.wood: (60, 160),
    MaterialCategory.crop_residue: (35, 100),
    MaterialCategory.mixed: (20, 60),
    MaterialCategory.other: (20, 80),
}

PATHWAYS = {
    MaterialCategory.organic: [
        ("compost", "Route to composting or soil amendment partners."),
        ("animal_feed_input", "Assess freshness for possible animal feed input."),
        ("biomass", "Aggregate for biomass or processing hubs when volume is high."),
    ],
    MaterialCategory.plastic: [
        ("recycling", "Sort by polymer type and route to recycling partners."),
        ("resale", "Bundle clean plastic packaging for bulk recovery buyers."),
    ],
    MaterialCategory.metal: [
        ("scrap_recovery", "Route to verified scrap-metal recovery partners."),
        ("resale", "Estimate resale value based on weight and metal quality."),
    ],
    MaterialCategory.textile: [
        ("reuse", "Match fabric offcuts with makers, upcyclers, or training hubs."),
        ("recycling", "Route unusable textiles to fiber recovery partners."),
    ],
    MaterialCategory.wood: [
        ("reuse", "Match wood residue with furniture, craft, or fuel-use partners."),
        ("biomass", "Aggregate sawdust or residue for biomass use."),
    ],
    MaterialCategory.crop_residue: [
        ("soil_input", "Route crop residue into compost, mulch, or soil restoration pathways."),
        ("processing", "Match with processors that convert residue into useful inputs."),
    ],
}


def classify_material(payload: ClassificationRequest) -> ClassificationResponse:
    text = payload.description.lower()
    predicted = payload.category_hint or MaterialCategory.other
    score = 0

    if not payload.category_hint:
        for category, keywords in CATEGORY_KEYWORDS.items():
            matches = sum(1 for keyword in keywords if keyword in text)
            if matches > score:
                predicted = category
                score = matches

    confidence = 0.92 if payload.category_hint else min(0.55 + (score * 0.12), 0.91)
    if predicted == MaterialCategory.other:
        confidence = 0.45

    contamination_risk = "low"
    if payload.condition == MaterialCondition.contaminated or "mixed" in text or "dirty" in text:
        contamination_risk = "high"
    elif payload.condition == MaterialCondition.stored:
        contamination_risk = "medium"

    unit_min, unit_max = BASE_VALUE_PER_KG.get(predicted, BASE_VALUE_PER_KG[MaterialCategory.other])
    condition_factor = 0.65 if contamination_risk == "high" else 0.82 if contamination_risk == "medium" else 1.0
    quantity = max(payload.quantity, 1)
    estimated_min = round(unit_min * quantity * condition_factor, 2)
    estimated_max = round(unit_max * quantity * condition_factor, 2)

    pathway_defs = PATHWAYS.get(predicted, [("manual_review", "Review material details and route to the closest verified recovery partner.")])
    pathways = [
        CircularPathwayRead(
            pathway_type=pathway_type,
            priority=index + 1,
            description=description,
            impact_label="landfill diversion",
        )
        for index, (pathway_type, description) in enumerate(pathway_defs)
    ]

    summary = (
        f"ReSourceIQ classified this as {predicted.value.replace('_', ' ')} with {confidence:.0%} confidence. "
        f"Upura recommends {pathways[0].pathway_type.replace('_', ' ')} as the first recovery route."
    )

    return ClassificationResponse(
        predicted_category=predicted.value,
        confidence=round(confidence, 2),
        contamination_risk=contamination_risk,
        estimated_value_min=estimated_min,
        estimated_value_max=estimated_max,
        recommendation_summary=summary,
        pathways=pathways,
        signals={
            "matched_keywords": score,
            "condition_factor": condition_factor,
            "location": payload.location,
            "engine_modules": ["ReSourceIQ", "Upura"],
        },
    )
