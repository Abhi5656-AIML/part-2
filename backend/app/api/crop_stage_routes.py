from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.database import get_db

from app.models.farmer import Farmer

from app.models.crop_stage_tracking import (
    CropStageTracking
)

from app.services.weather.weather_service import (
    WeatherService
)

from app.services.crop_stage.crop_stage_engine import (
    CropStageEngine
)

from app.services.crop_stage.stage_tracker import (
    update_crop_stage
)

router = APIRouter(
    prefix="/crop-stage",
    tags=["Crop Stage"]
)


@router.get("/{farmer_id}")
def get_crop_stage(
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

    avg_temperature = weather["temperature"]

    previous_stage_record = db.query(
        CropStageTracking
    ).filter(
        CropStageTracking.farmer_id == farmer_id
    ).first()

    previous_stage = None

    if previous_stage_record:
        previous_stage = (
            previous_stage_record.current_stage
        )

    stage_result = (
        CropStageEngine.calculate_stage(
            sowing_date=farmer.sowing_date,
            avg_temperature=avg_temperature,
            previous_stage=previous_stage
        )
    )

    update_crop_stage(
        db,
        farmer_id,
        stage_result["current_stage"]
    )

    return stage_result