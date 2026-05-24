from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.database import get_db

from app.models.farmer import Farmer

from app.services.weather.weather_service import (
    WeatherService
)

router = APIRouter(
    prefix="/weather",
    tags=["Weather"]
)


@router.get("/current/{farmer_id}")
def current_weather(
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

    return weather