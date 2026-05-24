from pydantic import BaseModel
from typing import Optional


class CurrentWeatherResponse(BaseModel):
    temperature: float
    humidity: int
    pressure: int
    rainfall_mm: float
    wind_speed: float
    weather_condition: str
    irrigation_recommendation: str