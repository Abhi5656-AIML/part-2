from sqlalchemy.orm import Session
from datetime import date

from app.models.crop_stage_tracking import (
    CropStageTracking
)


def update_crop_stage(
    db: Session,
    farmer_id: int,
    stage: str
):

    existing = db.query(
        CropStageTracking
    ).filter(
        CropStageTracking.farmer_id == farmer_id
    ).first()

    if existing:

        existing.current_stage = stage
        existing.updated_at = date.today()

    else:

        new_stage = CropStageTracking(
            farmer_id=farmer_id,
            current_stage=stage,
            updated_at=date.today()
        )

        db.add(new_stage)

    db.commit()