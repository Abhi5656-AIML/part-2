from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.models.farmer import Farmer
from app.schemas.farmer_schema import FarmerCreate, FarmerResponse

router = APIRouter(
    prefix="/farmer",
    tags=["Farmer"]
)


@router.post("/register", response_model=FarmerResponse)
def register_farmer(
    farmer: FarmerCreate,
    db: Session = Depends(get_db)
):

    existing_farmer = db.query(Farmer).filter(
        Farmer.phone == farmer.phone
    ).first()

    if existing_farmer:
        raise HTTPException(
            status_code=400,
            detail="Phone number already registered"
        )

    new_farmer = Farmer(
        farmer_name=farmer.farmer_name,
        phone=farmer.phone,
        latitude=farmer.latitude,
        longitude=farmer.longitude,
        soil_type=farmer.soil_type,
        sowing_date=farmer.sowing_date,
        irrigation_type=farmer.irrigation_type,
        farm_dim=farmer.farm_dim,
        maize_var=farmer.maize_var,
        water_source=farmer.water_source
    )

    db.add(new_farmer)
    db.commit()
    db.refresh(new_farmer)

    return new_farmer