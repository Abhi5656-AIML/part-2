from sqlalchemy import Column, Integer, String, Float, Date, TIMESTAMP
from sqlalchemy.sql import func

from app.config.database import Base


class Farmer(Base):
    __tablename__ = "pro"

    farmer_id = Column(Integer, primary_key=True, index=True)
    farmer_name = Column(String(100))
    phone = Column(String(15))
    latitude = Column(Float)
    longitude = Column(Float)
    soil_type = Column(String(50))
    sowing_date = Column(Date)
    irrigation_type = Column(String(50))
    farm_dim = Column(Float)
    maize_var = Column(String(50))
    water_source = Column(String(50))
    created_at = Column(TIMESTAMP, server_default=func.now())