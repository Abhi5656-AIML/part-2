from pydantic import BaseModel
from datetime import date


class FarmerCreate(BaseModel):
    farmer_name: str
    phone: str
    latitude: float
    longitude: float
    soil_type: str
    sowing_date: date
    irrigation_type: str
    farm_dim: float
    maize_var: str
    water_source: str


class FarmerResponse(FarmerCreate):
    farmer_id: int

    class Config:
        from_attributes = True