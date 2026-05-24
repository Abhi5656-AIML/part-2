from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    ForeignKey
)

from app.config.database import Base


class CropStageTracking(Base):

    __tablename__ = "crop_stage_tracking"

    stage_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    farmer_id = Column(
        Integer,
        ForeignKey("pro.farmer_id")
    )

    current_stage = Column(String(50))

    updated_at = Column(Date)