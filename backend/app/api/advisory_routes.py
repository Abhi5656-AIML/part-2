from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.database import get_db

from app.models.farmer import Farmer

from app.services.weather.weather_service import (
    WeatherService
)

from app.services.crop_stage.crop_stage_engine import (
    CropStageEngine
)

from app.advisory_engine.orchestrator import (
    AdvisoryOrchestrator
)

router = APIRouter(
    prefix="/advisory",
    tags=["Advisory"]
)


@router.get("/{farmer_id}")
def generate_advisory(
    farmer_id: int,
    db: Session = Depends(get_db)
):

    farmer = db.query(Farmer).filter(
        Farmer.farmer_id == farmer_id
    ).first()

    if not farmer:
        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    weather = WeatherService.get_current_weather(
        farmer.latitude,
        farmer.longitude
    )

    crop_stage_data = (
        CropStageEngine.calculate_stage(
            sowing_date=farmer.sowing_date,
            avg_temperature=(
                weather["temperature"]
            )
        )
    )

    advisory = (
        AdvisoryOrchestrator.generate(
            farmer,
            weather,
            crop_stage_data
        )
    )

    return advisory