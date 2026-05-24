from pydantic import BaseModel


class CropStageResponse(BaseModel):

    current_stage: str

    total_gdd: float

    days_after_sowing: int

    stage_confidence: float

    recommendation: str