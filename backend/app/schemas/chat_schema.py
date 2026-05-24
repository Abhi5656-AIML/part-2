from pydantic import BaseModel


class ChatRequest(BaseModel):

    farmer_id: int

    query: str

    language: str = "en"


class ChatResponse(BaseModel):

    intent: str

    response: str

    language: str