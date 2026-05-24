from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.config.database import get_db

from app.models.farmer import Farmer

from app.schemas.chat_schema import (
    ChatRequest
)

from app.slm.pipeline.chat_pipeline import (
    ChatPipeline
)

router = APIRouter(
    prefix="/chat",
    tags=["Conversational AI"]
)


@router.post("/")
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):

    farmer = db.query(Farmer).filter(
        Farmer.farmer_id ==
        request.farmer_id
    ).first()

    if not farmer:

        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    result = ChatPipeline.process(

        farmer=farmer,

        query=request.query,

        language=request.language
    )

    return result